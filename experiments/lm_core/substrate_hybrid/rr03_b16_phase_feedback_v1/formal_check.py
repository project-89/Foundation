"""One marked Mathlib-only assembly: upstream 23 and owned 12 declarations."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess

from ..rr03_b14_finite_precision_bridge_v1 import formal_check as upstream

BASE=Path(__file__).resolve().parent
OWNED=('consumed_feedback_composition','bounded_division_conversion','tiny_divisor_bound',
       'tiny_conversion','divisor_from_exponent','bounded_divisor_width','phase_target_bound',
       'phase_protected_bound','concrete_phase_budget','phase_episode_margin','phase_true','phase_false')
NAMESPACE='Foundation.Rung0.RR03PhaseFeedbackBridge'


def assemble():
    prior=(BASE.parent/'rr03_b14_finite_precision_bridge_v1/FinitePrecisionBridge.lean').read_text()
    upstream.source_check(prior)
    source=(BASE/'PhaseFeedbackBridge.lean').read_text()
    if re.search(r'\b(sorry|admit|native_decide|sorryAx)\b|^\s*(axiom|opaque|unsafe|partial|import)\b',source,re.M):
        raise ValueError('owned source boundary')
    if tuple(re.findall(r'^theorem (\w+)',source,re.M))!=OWNED:raise ValueError('owned theorem census')
    if tuple(re.findall(r'^#print axioms (\w+)$',source,re.M))!=OWNED:raise ValueError('owned axiom census')
    if any(not line.startswith('#print axioms ') for line in source.splitlines() if line.lstrip().startswith('#')):
        raise ValueError('unexpected command')
    joined=prior+'\n'+source
    pattern=r'^(?=(?:abbrev|def|theorem) (\w+))'
    names=re.findall(pattern,joined,re.M)
    if len(names)!=len(set(names)):raise ValueError('duplicate declaration marker')
    def marker(name):return '#eval do\n  let s ← IO.getStderr\n  s.putStrLn "RR03_B16_BEGIN '+name+'"\n  s.flush\n\n'
    marked=re.sub(pattern,lambda m:marker(m[1]),joined,flags=re.M)
    reverse=marked
    for name in names:
        if reverse.count(marker(name))!=1:raise ValueError('marker census')
        reverse=reverse.replace(marker(name),'',1)
    if reverse!=joined:raise ValueError('nonreversible assembly')
    return marked.encode(),names


def parse_axioms(raw):
    result=upstream.parse_axioms(raw)
    for name in OWNED:
        full=NAMESPACE+'.'+name
        matches=re.findall("'"+re.escape(full)+r"' depends on axioms: \[([^\]]*)\]",raw,re.S)
        empty=raw.count(f"'{full}' does not depend on any axioms")
        if len(matches)+empty!=1:raise ValueError('axiom census:'+full)
        axioms={x.strip() for x in matches[0].split(',') if x.strip()} if matches else set()
        if not axioms<={'propext','Classical.choice','Quot.sound'}:raise ValueError('disallowed axiom')
        result[full]=sorted(axioms)
    return result


def run(pc,budget,artifacts,expected_sha):
    from ci import lean_cache
    from ..rr01_runtime_repair_v1 import cache
    assembly,names=assemble()
    if sha256(assembly).hexdigest()!=expected_sha:raise ValueError('assembly digest')
    artifacts.append('assembly.lean',assembly)
    # Positive, missing, duplicate and disallowed parser fixtures do not compile anything.
    inventory=[upstream.NAMESPACE+'.'+x for x in upstream.OWNED]+[NAMESPACE+'.'+x for x in OWNED]
    good='\n'.join(f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" for name in inventory)
    if len(parse_axioms(good))!=35:raise ValueError('parser ruler')
    for bad in (good.split('\n',1)[1],good+'\n'+good.split('\n')[0],good.replace('propext','sorryAx',1)):
        try:parse_axioms(bad)
        except ValueError:continue
        raise ValueError('negative parser ruler')
    if any(k.startswith(('LEAN_','LAKE_','DYLD_')) or k=='ELAN_TOOLCHAIN' for k in os.environ):
        raise ValueError('toolchain override')
    manifest,_=cache.read_manifest();cache.authenticate(cache.TOOLCHAIN_ROOT,manifest['toolchain'])
    def runner(argv,*,cwd,check):
        if tuple(argv)!=lean_cache.PREFLIGHT_ARGV or Path(cwd).resolve()!=Path.cwd().resolve() or check:
            raise ValueError('unexpected preflight')
        pc.run_bounded([cache.LAKE,*argv[1:]],budget)
        return subprocess.CompletedProcess(argv,0)
    budget.phase='authenticated_no_build_mathlib'
    receipt=lean_cache.verify(Path.cwd().resolve(),runner=runner)
    budget.phase='owned_lean_audit'
    budget.capture={'stdout':'formal.stdout.txt','stderr':'formal.stderr.txt'}
    budget.capture_bytes={'stdout':0,'stderr':0}
    try:
        stdout=pc.run_bounded([cache.LAKE,'env',cache.LEAN,'--memory=16384','--threads=1',
            '-DElab.async=false','-DstderrAsMessages=false','--stdin'],budget,assembly)
    finally:budget.capture=None
    axioms=parse_axioms(stdout)
    stderr=(artifacts.root/'formal.stderr.txt').read_text()
    if re.findall(r'^RR03_B16_BEGIN (\w+)$',stderr,re.M)!=names:raise ValueError('executed marker census')
    return {'passed':True,'axioms':axioms,'markers':names,'assembly_sha256':expected_sha,
            'cache_identity':receipt['identity'],'registry_promotion':False}

"""B16 protected digital updates whose own-score feedback may come from phases.

No exact current-bank score or target-error oracle is used in a phase update.
Execution belongs only to the frozen registered qualification/toy commands.
"""
from copy import deepcopy
from hashlib import sha256
import json
import math
import struct

from ..rr03_b14_finite_precision_bridge_v1 import learner as L

FEEDBACK = ('phase', 'digital', 'frozen', 'severed')
VERSION = 'RR03-B16-phase-feedback-v1'


class ReaderFailure(RuntimeError):
    """Fatal observation/run failure; never a zero score or bank refusal."""


COST_FIELDS=frozenset(('signed_coordinates','rail_coefficients','anchors','directed_edges',
    'solver_calls','node_updates','edge_sines','normal_samples','phase_remainders',
    'clamp_assignments','weight_conversions','decoder_tans','rng_u32','rng_u64','rng_fill_bytes','input_bytes'))


def parse_response(value,request=None):
    # Live checks are protocol/domain checks ONLY, never an exact-score ruler.
    def fields(obj,keys):
        if type(obj) is not dict or set(obj)!=set(keys.split()):raise ReaderFailure('reader envelope fields')
    def integer(x,lo=0,hi=(1<<64)-1):return type(x) is int and lo<=x<=hi
    def number(x,bound=1e20):return type(x) in (int,float) and abs(x)<=bound and math.isfinite(x)
    def vector(xs,n,predicate):
        if type(xs) is not list or len(xs)!=n or not all(predicate(x) for x in xs):raise ReaderFailure('reader envelope vector')
    if type(value) is not dict or value.get('status') != 'ok':
        raise ReaderFailure('reader missing/malformed/execution_failed')
    fields(value,'status reason scores signed_angles answer trace trace_bytes phase_bits state state_bytes scratch cost')
    if value['reason'] is not None:raise ReaderFailure('ok reader has failure reason')
    for name in ('state_bytes','trace_bytes'):
        if not integer(value[name],1,16*1024**2):raise ReaderFailure('reader serialized size')
    vector(value['phase_bits'],36,lambda x:integer(x,0,(1<<32)-1))
    vector(value['signed_angles'],3,lambda x:number(x,1))
    if type(value['trace']) is not list or not 1<=len(value['trace'])<=11:raise ReaderFailure('reader trace shape')
    for row in value['trace']:
        fields(row,'step bits')
        if not integer(row['step'],0,512):raise ReaderFailure('reader trace step')
        vector(row['bits'],3,lambda x:integer(x,0,(1<<32)-1))
    state=value['state'];fields(state,'weights signs graph coupling phase config rng_policy mode')
    vector(state['weights'],3,lambda x:type(x) is list and len(x)==16 and all(integer(y,-L.BOUND,L.BOUND) for y in x))
    vector(state['signs'],16,lambda x:integer(x,-1,1) and x!=0)
    if state['mode'] not in ('evolved','frozen','severed') or state['rng_policy']!='StdRng_seed0_per_request':
        raise ReaderFailure('reader configuration identity')
    if request is not None and any(state[k]!=request[k] for k in ('weights','signs','mode')):
        raise ReaderFailure('reader request identity')
    graph=state['graph'];fields(graph,'n_nodes n_edges src dst row_ptr sublattice')
    if graph['n_nodes']!=36 or graph['n_edges']!=198 or graph['sublattice'] is not None:raise ReaderFailure('reader graph shape')
    for key in ('src','dst'):vector(graph[key],198,lambda x:integer(x,0,35))
    vector(graph['row_ptr'],37,lambda x:integer(x,0,198))
    coupling=state['coupling'];fields(coupling,'k_slow k_fast k_succ n_edges k_min k_max')
    if coupling['n_edges']!=198 or not all(number(coupling[k]) for k in ('k_min','k_max')):raise ReaderFailure('reader coupling shape')
    for key in ('k_slow','k_fast'):vector(coupling[key],198,number)
    vector(coupling['k_succ'],0,number)
    phase=state['phase'];fields(phase,'theta omega amplitude n')
    if phase['n']!=36:raise ReaderFailure('reader phase size')
    for key in ('theta','omega','amplitude'):vector(phase[key],36,number)
    config=state['config'];fields(config,'dt substeps noise_d per_node_noise drive_scale')
    if (not integer(config['substeps']) or not all(number(config[k]) for k in ('dt','noise_d','drive_scale')) or
        config!={'dt':0.0625,'substeps':1,'noise_d':0.0,'per_node_noise':None,'drive_scale':0.0}):
        raise ReaderFailure('reader fixed config')
    if type(value['cost']) is not dict or set(value['cost'])!=COST_FIELDS or not all(integer(x) for x in value['cost'].values()):
        raise ReaderFailure('reader cost shape')
    scratch=value['scratch']
    fields(scratch,'solver_drift_f32 clamps_f32 input_edge_pairs_u32 reverse_map_u32 graph_construction_degree_u32 graph_construction_offset_u32 rng_std_bytes normal_distribution_bytes input_buffer_limit_bytes scope')
    if type(scratch['scope']) is not str or not all(integer(x) for k,x in scratch.items() if k!='scope'):
        raise ReaderFailure('reader scratch shape')
    scores = value.get('scores')
    if type(scores) is not list or len(scores) != 3:
        raise ReaderFailure('reader score shape')
    if any(type(x) not in (int,float) or type(x) is bool or not math.isfinite(x)
           or abs(x)>255 for x in scores):
        raise ReaderFailure('reader score domain')
    scores = [float(x) for x in scores]
    expected = sum(1<<i for i,x in enumerate(scores) if x>0.5) if all(abs(x)>0.5 for x in scores) else None
    answer = value.get('answer')
    if answer is not None and (type(answer) is not int or not 0<=answer<8):
        raise ReaderFailure('reader answer type')
    if answer != expected: raise ReaderFailure('reader threshold protocol')
    return scores, answer


def quantize_score(score, meter, trace=None):
    trace={} if trace is None else trace
    trace.update(complete=False,stage='validate_score',received_repr=repr(score))
    if type(score) not in (int,float) or type(score) is bool or not math.isfinite(score) or abs(score)>255:
        raise ReaderFailure('feedback score domain')
    score = float(score)
    bits = struct.unpack('>Q',struct.pack('>d',score))[0]
    trace.update(consumed_score=score,binary64_bits=bits,stage='decode_bits')
    meter.checked(bits); meter.structural_steps += 6
    sign = -1 if bits>>63 else 1
    exponent = (bits>>52)&2047
    mantissa = (bits&((1<<52)-1)) + ((1<<52) if exponent else 0)
    meter.checked(mantissa)
    trace.update(sign=sign,mantissa=mantissa,float_validation_calls=1,binary64_decode_calls=1,stage='exponent')
    shift = meter.add(meter.sub(exponent,1075) if exponent else -1074,24)
    d = meter.sub(0,shift)
    trace.update(scaled_divisor_exponent=d,stage='rounding')
    if d>=55:
        # No huge denominator allocation. M<2^53 implies M/2^d<1/4.
        result = 0; trace.update(case='tiny',rounding_residual=None)
    elif 0<=d<55:
        divisor = meter.checked(1<<d)
        trace.update(case='bounded_division',divisor=divisor)
        try:
            result,residual = meter.rounded(meter.mul(sign,mantissa),divisor)
        except L.CertificateError as exc:
            raise ReaderFailure('feedback conversion certificate') from exc
        trace.update(case='bounded_division',divisor=divisor,rounding_residual=residual)
    else:
        raise ReaderFailure('feedback exponent inconsistent with score bound')
    meter.checked(result)
    trace.update(quantized_score=result,complete=True,stage='complete')
    return result,trace


def propose(weights, cue, protected, value, meter, feedback, reader, trace):
    trace.update(proposal_complete=False,operation_start=meter.operations,stage='direction')
    direction,trace = L.direction(cue,protected,meter,'projected',trace)
    if direction is None: return None
    trace['feedback_started']=True
    trace['stage']='feedback'
    scores=[];conversions=[]
    trace['feedback']={'mode':feedback,'conversions':conversions}
    if feedback == 'digital':
        for w in weights:
            conversion={'complete':False};conversions.append(conversion)
            raw=meter.dot(w,cue);conversion['digital_raw_score']=raw
            z,residual=meter.rounded(raw,L.S)
            scores.append(z);conversion.update(digital_raw_score=raw,reader_residual=residual,quantized_score=z,complete=True)
    else:
        if reader is None: raise ReaderFailure('missing phase reader')
        try:measured,detail=reader(weights,cue)
        except ReaderFailure as exc:
            trace['feedback'].update(fatal=str(exc),transport_id=getattr(exc,'transport_id',None));raise
        trace['feedback']['reader']=detail
        if type(measured) is not list or len(measured)!=3: raise ReaderFailure('feedback vector')
        for score in measured:
            certificate={'complete':False};conversions.append(certificate)
            z,_=quantize_score(score,meter,certificate)
            scores.append(z)
    trace.update(bits=[],candidate=[],stage='update')
    for bit,(w,z) in enumerate(zip(weights,scores,strict=True)):
        detail={'bit':bit,'own_score':z,'complete':False,'rounding_residuals':[],'partial_candidate':[]}
        trace['bits'].append(detail)
        target=L.S if value>>bit&1 else -L.S
        error=meter.sub(target,z);detail['error']=error
        if not meter.compare(meter.absolute(error),256*L.S,'le'): raise L.Refusal('error_bound')
        for x,v in zip(w,direction,strict=True):
            shift,residual=meter.rounded(meter.mul(error,v),L.S)
            detail['rounding_residuals'].append(residual)
            detail['partial_candidate'].append(meter.add(x,shift))
        meter.range(detail['partial_candidate'],L.BOUND)
        detail['complete']=True
        trace['candidate'].append(tuple(detail['partial_candidate']))
    trace['proposal_complete']=True
    return tuple(trace['candidate'])


class Memory:
    def __init__(self, feedback, domain=L.DOMAINS[0], lineage=0, reader=None):
        if feedback not in FEEDBACK: raise ValueError('feedback mode')
        self.feedback,self.reader=feedback,reader
        self.core=L.Memory('projected',domain,lineage)

    def checkpoint(self,meter=None):
        inner=self.core.checkpoint(meter)
        raw=L.canonical({'version':VERSION,'feedback':self.feedback,'state':json.loads(inner)})
        if meter is not None:
            meter.codec_bytes+=len(raw);meter.structural_steps+=110
        if len(raw)>L.BYTE_LIMIT: raise L.Refusal('checkpoint_bytes')
        return raw

    @classmethod
    def restore(cls,raw,reader=None,meter=None):
        if type(raw) is not bytes or len(raw)>L.BYTE_LIMIT: raise ValueError('checkpoint bytes')
        data=json.loads(raw,object_pairs_hook=L.unique)
        if type(data) is not dict or set(data)!={'version','feedback','state'} or data['version']!=VERSION:
            raise ValueError('checkpoint schema')
        if data['feedback'] not in FEEDBACK: raise ValueError('checkpoint feedback')
        core=L.Memory.restore(L.canonical(data['state']),meter)
        if core.mode!='projected': raise ValueError('checkpoint digital update mode')
        obj=cls(data['feedback'],core.domain,core.lineage,reader);obj.core=core
        if meter is not None:
            meter.codec_bytes+=len(raw);meter.structural_steps+=110
        if obj.checkpoint(meter)!=raw: raise ValueError('noncanonical checkpoint')
        return obj

    def observe(self,key,value,tick):
        L.integer(key,0,65535);L.integer(value,0,7);L.integer(tick,self.core.clock+1,32)
        meter=L.Meter();before=self.checkpoint(meter)
        work=self.restore(before,self.reader,meter);core=work.core
        core.clock=tick;meter.structural_steps+=30
        core.tags=[t if t is not None and tick-t[1]<L.HORIZON else None for t in core.tags]
        slot=(tick-1)%L.HORIZON;core.tags[slot]=None
        report={'current':{},'history':{},'supplied_value':value,'feedback_mode':self.feedback}
        for name,address,kind in (('current',key,'C'),('history',slot,'H')):
            trace={'admitted':False};report[name]=trace
            try:
                meter.structural_steps+=20+4*len(core.keys)+4*len(core.tags)
                if kind=='C' and key not in core.keys and len(core.keys)>=L.CAPACITY:
                    raise L.Refusal('current_capacity')
                ids=([k for k in core.keys if k!=key] if kind=='C' else
                     [s for s,t in enumerate(core.tags) if t is not None and s!=slot])
                trace.update(protected_ids=ids,reference_ids=ids)
                protected=[core._cue(kind,k,meter) for k in ids]
                candidate=propose(getattr(core,name),core._cue(kind,address,meter),protected,value,
                                  meter,self.feedback,self.reader,trace)
                if candidate is None: continue
                previous=getattr(core,name);keys,tags=core.keys[:],deepcopy(core.tags)
                setattr(core,name,candidate)
                if kind=='C':core.keys=sorted(set(core.keys+[key]))
                else:core.tags[slot]=[key,tick]
                try:work.checkpoint(meter)
                except L.Refusal:
                    setattr(core,name,previous);core.keys,core.tags=keys,tags
                    raise
                trace['admitted']=True
            except L.Refusal as exc:
                trace['refusal']=str(exc)
            except (ReaderFailure,L.CertificateError) as exc:
                trace['fatal']=str(exc)
                report.update(cost=meter.audit(),observation_committed=False,
                    before_checkpoint_hex=before.hex(),temporary_checkpoint_hex=work.checkpoint().hex(),
                    forensic_serialization_unmetered=True)
                exc.partial_observation=report
                raise
            finally:
                trace['operation_end']=meter.operations
        after=work.checkpoint(meter)
        self.core=core
        report.update(cost=meter.audit(),observation_committed=True,
            before_sha256=sha256(before).hexdigest(),after_sha256=sha256(after).hexdigest())
        return report

    def query_plan(self,key,at=None,meter=None):
        L.integer(key,0,65535)
        if at is None:
            address=key if key in self.core.keys else None;kind,bank='C','current'
        else:
            L.integer(at,1,32)
            address=next((i for i,t in enumerate(self.core.tags) if t==[key,at]),None)
            kind,bank='H','history'
        if meter is not None:meter.structural_steps+=20
        if address is None:return None
        cue=self.core._cue(kind,address,meter)
        return phase_request(getattr(self.core,bank),cue,'evolved')


def phase_request(weights,cue,mode):
    if mode not in ('evolved','frozen','severed'): raise ReaderFailure('phase mode')
    if len(cue)!=16 or any(x not in (-L.S//4,L.S//4) for x in cue):raise ReaderFailure('phase cue')
    return {'weights':[list(w) for w in weights],
            'signs':[1 if x>0 else -1 for x in cue],'mode':mode,'steps':512}

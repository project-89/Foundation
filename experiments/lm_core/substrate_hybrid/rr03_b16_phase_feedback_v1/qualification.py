"""Single registered conjunction: focused Lean + 26 source/adapter fixtures."""
import json
from pathlib import Path
import signal
import time
import unittest

from . import audit, formal_check, test_source, transport
from ..rr03_b15_oscillator_readout_v1 import qualification as q


def main(assembly_sha):
    from ..rr01_runtime_repair_v1 import process_control as pc
    old=pc.FREE_BYTES,pc.RSS_BYTES;pc.FREE_BYTES,pc.RSS_BYTES=5*1024**3,24*1024**3
    artifacts=transport.Artifacts(Path(__file__).with_name('artifacts')/'qualification_v1',64*1024**2)
    budget=transport.budget_for(pc,artifacts,870)
    summary={'status':'failed','formal':None,'fixtures':None,'errors':[]}
    def interrupt(sig,frame):raise InterruptedError('signal:'+str(sig))
    handlers={sig:signal.signal(sig,interrupt) for sig in (signal.SIGINT,signal.SIGTERM)}
    try:
        budget.check();summary['formal']=formal_check.run(pc,budget,artifacts,assembly_sha)
        pc.RSS_BYTES=2*1024**3;budget.next_poll=0;budget.phase='source_adapter_fixtures'
        budget.check();summary['dependencies']=q.authenticate()
        binary,summary['build']=q.build(pc,budget)
        reader=transport.Reader(binary,pc,budget,artifacts,'phase')
        test_source.LIVE=(reader,artifacts)
        suite=unittest.defaultTestLoader.loadTestsFromTestCase(test_source.Source)
        if suite.countTestCases()!=26:raise RuntimeError('fixture inventory')
        result=unittest.TextTestRunner(verbosity=2,failfast=True).run(suite)
        summary['fixtures']={'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),
                             'requests':reader.requests,'child_launches':reader.calls}
        # Audit every live response after all fixtures, including the exact consumed score.
        records,summary['reader_audit']=audit.readers(artifacts,['phase'],budget)
        for line in (artifacts.root/'fixture_observations.jsonl').open():
            row=json.loads(line);row['arm']='phase'
            artifacts.row('fixture_update_audit.jsonl',audit.observation(row,records))
        if not result.wasSuccessful() or reader.requests!=14:raise RuntimeError('qualification conjunction failed')
        budget.check();summary['status']='qualified_unadjudicated'
    except BaseException as exc:
        summary['errors'].append(repr(exc));raise
    finally:
        summary.update(seconds=time.monotonic()-budget.started,peak_observed_rss_bytes=budget.peak_observed_rss,
                       stream_bytes=budget.stream_bytes,artifact_bytes_before_summary=artifacts.total)
        artifacts.row('summary.json',summary);artifacts.finish()
        for sig,handler in handlers.items():signal.signal(sig,handler)
        pc.FREE_BYTES,pc.RSS_BYTES=old
        print(json.dumps(summary),flush=True)

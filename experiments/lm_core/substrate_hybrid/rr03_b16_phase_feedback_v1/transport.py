"""Answer-blind fresh-child transport. No reference score or scientific gate here."""
from hashlib import sha256
import json
from pathlib import Path
import time

from . import learner as B
from ..rr03_b15_oscillator_readout_v1 import qualification as q


class Artifacts:
    def __init__(self, root, cap):
        self.root,self.cap,self.total,self.files,self.sizes=root,cap,0,{},{}
        root.mkdir(parents=True,exist_ok=False)

    def append(self,name,data):
        if Path(name).name!=name:raise ValueError('artifact name')
        size=self.sizes.get(name,0)
        if size+len(data)>32*1024**2 or self.total+len(data)>self.cap:
            raise RuntimeError('artifact ceiling')
        if name not in self.files:self.files[name]=(self.root/name).open('xb')
        if self.files[name].write(data)!=len(data):raise RuntimeError('short artifact write')
        self.files[name].flush();self.sizes[name]=size+len(data);self.total+=len(data)
        return [size,size+len(data)]

    def row(self,name,value):return self.append(name,q.canonical(value)+b'\n')

    def finish(self):
        inventory={name:{'bytes':size,'sha256':sha256((self.root/name).read_bytes()).hexdigest()}
                   for name,size in sorted(self.sizes.items())}
        self.row('manifest.json',inventory)
        for file in self.files.values():file.close()


def budget_for(pc,artifacts,seconds):
    parent=type(q.budget_for(pc,seconds))
    class Budget(parent):
        capture=None
        capture_bytes=None
        reader_stdout_bytes=0
        reader_stderr_bytes=0
        def emit(self,stream,chunk):
            if self.capture is not None:
                artifacts.append(self.capture[stream],chunk)
                self.capture_bytes[stream]+=len(chunk)
                if self.capture_bytes[stream]>16*1024**2:raise RuntimeError('child stream ceiling')
                if stream=='stdout':self.reader_stdout_bytes+=len(chunk)
                else:self.reader_stderr_bytes+=len(chunk)
                return
            super().emit(stream,chunk)
    return Budget(seconds=seconds)


class Reader:
    def __init__(self,binary,pc,budget,artifacts,arm,feedback_mode='evolved'):
        self.binary,self.pc,self.budget,self.artifacts=binary,pc,budget,artifacts
        self.arm,self.mode=arm,feedback_mode
        self.event='unset';self.calls=0;self.requests=0

    def batch(self,requests,purpose):
        if not requests:return []
        a=self.artifacts;prefix=self.arm
        names={'stdout':prefix+'.responses.jsonl','stderr':prefix+'.stderr.txt'}
        payload=b''.join(q.canonical(x)+b'\n' for x in requests)
        mapping={'id':f'{self.event}:{purpose}:{self.calls}','arm':self.arm,'purpose':purpose,
                 'requests':len(requests),'request_offsets':a.append(prefix+'.requests.jsonl',payload),
                 'response_start':a.sizes.get(names['stdout'],0),'stderr_start':a.sizes.get(names['stderr'],0),
                 'first_request_index':self.requests,'status':'started'}
        a.row('transport.jsonl',mapping)
        self.calls+=1;self.requests+=len(requests)
        self.budget.capture=names;self.budget.capture_bytes={'stdout':0,'stderr':0}
        started=time.monotonic();error=None
        try:
            raw=self.pc.run_bounded([str(self.binary)],self.budget,payload)
            if self.budget.capture_bytes['stderr']:raise B.ReaderFailure('reader stderr')
            lines=raw.splitlines()
            if len(lines)!=len(requests):raise B.ReaderFailure('missing/extra reader responses')
            results=[];offset=mapping['response_start']
            for i,line in enumerate(lines):
                result=json.loads(line,object_pairs_hook=B.L.unique)
                B.parse_response(result,requests[i])  # Protocol only. Exact bank/phase audit is post-hoc.
                results.append((result,{'transport_id':mapping['id'],'request_index':mapping['first_request_index']+i,
                    'response_offsets':[offset,offset+len(line.encode())+1]}))
                offset+=len(line.encode())+1
            mapping['status']='protocol_valid_unverified'
            return results
        except BaseException as exc:
            error=repr(exc);mapping['status']='fatal_unknown_partial_work'
            failure=B.ReaderFailure('phase transport/protocol: '+error)
            failure.transport_id=mapping['id']
            raise failure from exc
        finally:
            mapping.update(response_end=a.sizes.get(names['stdout'],0),stderr_end=a.sizes.get(names['stderr'],0),
                elapsed_seconds=time.monotonic()-started,error=error,
                accounting='raw response cost reports unverified until post-hoc; missing work unknown')
            self.budget.capture=None
            a.row('transport.jsonl',mapping)

    def feedback(self,weights,cue):
        request=B.phase_request(weights,cue,self.mode)
        result,detail=self.batch([request],'feedback')[0]
        scores,_=B.parse_response(result)
        return scores,detail

    def queries(self,memory,requests,purpose='query'):
        meter=B.L.Meter()
        plans=[memory.query_plan(key,at,meter) for key,at in requests]
        live=self.batch([p for p in plans if p is not None],purpose)
        it=iter(live);answers=[]
        for plan in plans:
            if plan is None:answers.append({'answer':None,'metadata_abstention':True})
            else:
                result,detail=next(it)
                answers.append({'answer':B.parse_response(result)[1],'metadata_abstention':False,**detail})
        return answers,meter.audit()

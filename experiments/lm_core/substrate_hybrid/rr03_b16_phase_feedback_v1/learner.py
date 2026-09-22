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


def parse_response(value):
    # Live checks are protocol/domain checks ONLY, never an exact-score ruler.
    if type(value) is not dict or value.get('status') != 'ok' or 'answer' not in value:
        raise ReaderFailure('reader missing/malformed/execution_failed')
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


def quantize_score(score, meter):
    if type(score) not in (int,float) or type(score) is bool or not math.isfinite(score) or abs(score)>255:
        raise ReaderFailure('feedback score domain')
    score = float(score)
    bits = struct.unpack('>Q',struct.pack('>d',score))[0]
    meter.checked(bits); meter.structural_steps += 6
    sign = -1 if bits>>63 else 1
    exponent = (bits>>52)&2047
    mantissa = (bits&((1<<52)-1)) + ((1<<52) if exponent else 0)
    meter.checked(mantissa)
    shift = meter.add(meter.sub(exponent,1075) if exponent else -1074,24)
    d = meter.sub(0,shift)
    trace = {'consumed_score':score,'binary64_bits':bits,'sign':sign,
             'mantissa':mantissa,'scaled_divisor_exponent':d,
             'float_validation_calls':1,'binary64_decode_calls':1}
    if d>=55:
        # No huge denominator allocation. M<2^53 implies M/2^d<1/4.
        result = 0; trace.update(case='tiny',rounding_residual=None)
    elif 0<=d<55:
        divisor = meter.checked(1<<d)
        try:
            result,residual = meter.rounded(meter.mul(sign,mantissa),divisor)
        except L.CertificateError as exc:
            raise ReaderFailure('feedback conversion certificate') from exc
        trace.update(case='bounded_division',divisor=divisor,rounding_residual=residual)
    else:
        raise ReaderFailure('feedback exponent inconsistent with score bound')
    meter.checked(result)
    trace['quantized_score']=result
    return result,trace


def propose(weights, cue, protected, value, meter, feedback, reader, trace):
    trace['proposal_complete']=False
    direction,trace = L.direction(cue,protected,meter,'projected',trace)
    if direction is None: return None
    trace['feedback_started']=True
    if feedback == 'digital':
        scores=[]; conversions=[]
        for w in weights:
            raw=meter.dot(w,cue); z,residual=meter.rounded(raw,L.S)
            scores.append(z); conversions.append({'digital_raw_score':raw,'reader_residual':residual,'quantized_score':z})
        trace['feedback']={'mode':'digital','conversions':conversions}
    else:
        if reader is None: raise ReaderFailure('missing phase reader')
        measured,detail=reader(weights,cue)
        if type(measured) is not list or len(measured)!=3: raise ReaderFailure('feedback vector')
        scores=[]; conversions=[]
        for score in measured:
            z,certificate=quantize_score(score,meter)
            scores.append(z); conversions.append(certificate)
        trace['feedback']={'mode':feedback,'reader':detail,'conversions':conversions}
    trace.update(bits=[],candidate=[])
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

"""Exactly 26 frozen fixtures; only 25/26 use the reader (14 total requests)."""
from fractions import Fraction as F
import json
import math
import struct
import unittest
from unittest.mock import patch

from . import learner as B
L=B.L
LIVE=None


def zero(weights,cue):return [0.0]*3,{'injected_fixture':True}


class Source(unittest.TestCase):
    def test_01_ties(self):
        for a,k in ((1,1),(-1,-1),(3,2),(-3,-2)):
            self.assertEqual(B.quantize_score(a/(2*L.S),L.Meter())[0],k)

    def test_02_signed_zero(self):
        for x,bits in ((0.0,0),(-0.0,1<<63)):
            k,t=B.quantize_score(x,L.Meter());self.assertEqual(k,0);self.assertEqual(t['binary64_bits'],bits)

    def test_03_tiny(self):
        for x in (5e-324,-5e-324,2.0**-100,2.0**-27):
            k,t=B.quantize_score(x,L.Meter());self.assertEqual(k,0);self.assertEqual(t['case'],'tiny')

    def test_04_endpoints(self):
        for x in (-255.0,255.0):self.assertEqual(B.quantize_score(x,L.Meter())[0],int(x)*L.S)

    def test_05_nonfinite(self):
        for x in (math.nan,math.inf,-math.inf):
            with self.assertRaises(B.ReaderFailure):B.quantize_score(x,L.Meter())

    def test_06_range(self):
        for x in (-256,256,True,'0'):
            with self.assertRaises(B.ReaderFailure):B.quantize_score(x,L.Meter())

    def test_07_width(self):
        class Meter(L.Meter):
            seen=[]
            def checked(self,x):self.seen.append(x);return super().checked(x)
        meter=Meter()
        for x in (5e-324,-5e-324,255.0,-255.0,0.5/L.S):B.quantize_score(x,meter)
        self.assertTrue(all(L.LO<=x<=L.HI for x in meter.seen))
        self.assertLessEqual(max(abs(x).bit_length() for x in meter.seen),65)

    def test_08_rounding_certificate(self):
        for x in (0.0,5e-324,-5e-324,0.5/L.S,-0.5/L.S,1.25,-17.3,255.0):
            k,t=B.quantize_score(x,L.Meter())
            self.assertLessEqual(abs(F(k,L.S)-F.from_float(x)),F(1,2*L.S))
            if t['case']=='bounded_division':
                self.assertEqual(t['rounding_residual'],t['divisor']*k-t['sign']*t['mantissa'])
                self.assertLessEqual(2*abs(t['rounding_residual']),t['divisor'])
        with patch.object(L.Meter,'rounded',side_effect=L.CertificateError('planted')):
            with self.assertRaises(B.ReaderFailure):B.quantize_score(1.0,L.Meter())

    def test_09_blind_callback(self):
        seen=[]
        def reader(weights,cue):seen.append((weights,cue));return zero(weights,cue)
        B.Memory('phase',reader=reader).observe(0,7,1)
        self.assertEqual(len(seen),2)
        self.assertTrue(all(len(w)==3 and len(c)==16 for w,c in seen))
        self.assertEqual(set(B.phase_request(*seen[0],'evolved')),{'weights','signs','mode','steps'})

    def test_10_failure_atomicity(self):
        bad=[None,{}, {'status':'execution_failed'}, {'status':'ok','answer':None},
             {'status':'ok','scores':[0,0,0]}, {'status':'ok','scores':[math.nan,0,0],'answer':None},
             {'status':'ok','scores':[256,0,0],'answer':None},
             {'status':'ok','scores':[0,0,0],'answer':1}]
        for value in bad:
            def reader(w,c):return B.parse_response(value)[0],{}
            m=B.Memory('phase',reader=reader);before=m.checkpoint()
            with self.assertRaises(B.ReaderFailure) as caught:m.observe(0,3,1)
            self.assertEqual(m.checkpoint(),before)
            self.assertFalse(caught.exception.partial_observation['observation_committed'])
        calls=[]
        def later(w,c):
            calls.append(1)
            if len(calls)==2:raise B.ReaderFailure('injected history transport failure')
            return zero(w,c)
        m=B.Memory('phase',reader=later);before=m.checkpoint()
        with self.assertRaises(B.ReaderFailure) as caught:m.observe(0,3,1)
        report=caught.exception.partial_observation
        self.assertTrue(report['current']['admitted']);self.assertIn('fatal',report['history'])
        self.assertEqual(m.checkpoint(),before)
        self.assertNotEqual(report['temporary_checkpoint_hex'],before.hex())
        self.assertGreater(report['cost']['integer_operations'],0)

    def test_11_zero_feedback(self):
        m=B.Memory('phase',reader=zero);r=m.observe(0,3,1)
        self.assertTrue(r['current']['admitted']);self.assertNotEqual(m.core.current,L.zeros())

    def test_12_score_matters(self):
        a=B.Memory('phase',reader=zero)
        b=B.Memory('phase',reader=lambda w,c:([0.25]*3,{}))
        a.observe(0,3,1);b.observe(0,3,1);self.assertNotEqual(a.core.current,b.core.current)

    def test_13_no_oracle(self):
        weights=((L.S,)+(0,)*15,)*3;original=L.Meter.dot
        def guard(m,a,b):
            if a in weights:raise AssertionError('actual own-score oracle')
            return original(m,a,b)
        with patch.object(L.Meter,'dot',guard),patch.object(L,'verify_error',side_effect=AssertionError('oracle')):
            self.assertIsNotNone(B.propose(weights,(L.S//4,)*16,[],3,L.Meter(),'phase',zero,{}))

    def test_14_protected_certificate(self):
        c=(L.S//4,)*16
        self.assertFalse(L.direction_certificate(c,c,[c],L.Meter())[0])
        with patch.object(L,'direction_certificate',return_value=(False,L.S2,[L.S2])):
            trace={};self.assertIsNone(B.propose(L.zeros(),c,[],3,L.Meter(),'phase',zero,trace))
            self.assertEqual(trace['refusal'],'certificate_tolerance')

    def test_15_floor(self):
        c=(L.S//4,)*16;trace={}
        self.assertIsNone(B.propose(L.zeros(),c,[c],3,L.Meter(),'phase',zero,trace))
        self.assertEqual(trace['refusal'],'innovation_floor')

    def test_16_revision(self):
        m=B.Memory('phase',reader=zero);m.observe(0,3,1)
        self.assertEqual(m.observe(0,6,2)['current']['protected_ids'],[])

    def test_17_coordinate(self):
        with self.assertRaisesRegex(L.Refusal,'coordinate_bound'):
            B.propose(((L.BOUND,)*16,)*3,(L.S//4,)*16,[],7,L.Meter(),'phase',zero,{})

    def test_18_operations(self):
        trace={}
        with self.assertRaisesRegex(L.Refusal,'integer_operations'):
            B.propose(L.zeros(),(L.S//4,)*16,[],3,L.Meter(450),'phase',zero,trace)
        self.assertFalse(trace['proposal_complete']);self.assertGreater(len(trace['normalization_residuals']),0)

    def test_19_capacity(self):
        m=B.Memory('phase',reader=zero);m.core.keys=list(range(8));r=m.observe(8,3,1)
        self.assertEqual(r['current']['refusal'],'current_capacity');self.assertTrue(r['history']['admitted'])

    def test_20_expiry(self):
        m=B.Memory('phase',reader=zero);m.observe(0,3,1)
        with patch.object(B,'propose',side_effect=L.Refusal('planted')):m.observe(1,6,5)
        self.assertEqual(m.core.clock,5);self.assertEqual(m.core.tags,[None]*4)
        self.assertIsNone(m.query_plan(0,1));self.assertIsNotNone(m.query_plan(0))

    def test_21_invalid_atomic(self):
        m=B.Memory('phase',reader=zero);before=m.checkpoint()
        for args in ((True,0,1),(0,False,1),(-1,0,1),(0,8,1),(0,0,33)):
            with self.assertRaises(ValueError):m.observe(*args)
            self.assertEqual(m.checkpoint(),before)

    def test_22_checkpoint(self):
        for mode in B.FEEDBACK:
            m=B.Memory(mode,reader=zero);m.observe(0,3,1);raw=m.checkpoint()
            self.assertEqual(B.Memory.restore(raw,zero).checkpoint(),raw)
            self.assertEqual(B.Memory.restore(raw).feedback,mode)

    def test_23_bad_checkpoint(self):
        raw=B.Memory('phase').checkpoint();data=json.loads(raw)
        for bad in (b' '*(L.BYTE_LIMIT+1),raw+b' ',b'{"version":0,"version":1}',
                    L.canonical({**data,'feedback':'unknown'}),b'{}'):
            with self.assertRaises(ValueError):B.Memory.restore(bad)

    def test_24_query_immutable(self):
        m=B.Memory('phase',reader=zero);m.observe(0,3,1);before=m.checkpoint()
        m.query_plan(0);m.query_plan(0,1);m.query_plan(7)
        self.assertEqual(before,m.checkpoint())

    def test_25_actual_feedback(self):
        reader,artifacts=LIVE;reader.event='fixture25'
        m=B.Memory('phase',reader=reader.feedback)
        for key,value,tick in ((0,3,1),(1,5,2),(0,6,3)):
            before=m.checkpoint();report=m.observe(key,value,tick)
            artifacts.row('fixture_observations.jsonl',{'key':key,'value':value,'tick':tick,
                'before':before.hex(),'after':m.checkpoint().hex(),'result':report})
            self.assertTrue(report['current']['admitted']);self.assertTrue(report['history']['admitted'])
        answers,_=reader.queries(m,[(0,None),(1,None),(0,1),(1,2),(0,3)])
        self.assertEqual([r['answer'] for r in answers],[6,5,3,5,6])
        artifacts.row('fixture_queries.jsonl',answers)

    def test_26_planted_null(self):
        reader,artifacts=LIVE;reader.event='fixture26'
        requests=[B.phase_request(((4*L.S,)+(0,)*15,)*3,(L.S//4,)*16,mode)
                  for mode in ('evolved','frozen','severed')]
        results=reader.batch(requests,'planted')
        self.assertEqual([r['answer'] for r,_ in results],[7,None,None])
        self.assertEqual(reader.requests,14)

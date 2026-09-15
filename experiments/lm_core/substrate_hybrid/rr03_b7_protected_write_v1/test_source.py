"""Only deterministic planted fixtures; no real training, sampling or Lean."""
import ast
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
import io
from pathlib import Path
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch

from . import admission as A, experiment as E, formal_check as L
from ..rr03_b6_memory_repair_v1 import test_source as B6

RepairTests = B6.RepairTests
CustodyTests = B6.CustodyTests


class AdmissionTests(unittest.TestCase):
    def test_strict_sample_thresholds_and_types(self):
        for p, target, expected in ((4352, True, False), (4353, True, True),
                                    (3712, False, False), (3711, False, True)):
            self.assertEqual(A.acquisition_check(p, target), expected)
            self.assertEqual(A.protection_check(p, F(0))[1], expected)
        for p in (3968, 4032, 4096):
            self.assertEqual(A.protection_check(p, F(0)), (None, False))
        for p in (True, -1, 8193, 1.0):
            with self.assertRaises(ValueError): A.protection_check(p, F(0))
        for d in (0, F(-1), 0.0):
            with self.assertRaises(ValueError): A.protection_check(5000, d)
        with self.assertRaises(ValueError): A.acquisition_check(5000, 1)

    def test_damage_spends_slack_and_guard_not_vacuous(self):
        self.assertEqual(A.protection_check(4608, F(1, 64)), (True, True))
        self.assertEqual(A.protection_check(3456, F(1, 64)), (False, True))
        self.assertFalse(A.protection_check(4608, F(1, 32))[1])
        self.assertFalse(A.protection_check(3456, F(1, 32))[1])

    def test_own_coordinate_bound_matches_evaluator_only_in_fixture(self):
        state = A.C.initial(128, 75, 4)
        later = A.C.State(tuple((i % 3 - 1) * 500 for i in range(128)), 75, 4, state.seen)
        audit = A.costs()
        with patch.object(A.C, "cue_for", A.partitioned_cue):
            for atom in range(75):
                cue = A.B.active_cue(A.partitioned_cue(state, atom), 128)
                bound = A.structural_damage(state, later, cue, audit)
                self.assertLessEqual(abs(A.G.mean(later, atom) - A.G.mean(state, atom)), bound)
        self.assertEqual(audit["guard_cutoff_evaluations"], 75 * 8)

    def test_both_geometries_preserve_current_and_cross_separation(self):
        a, b = A.Memory("base8").bank, A.Memory("base24").bank
        self.assertEqual((a.atoms, b.atoms), (75, 123))
        for atom in range(75):
            self.assertEqual(A.partitioned_cue(a, atom), A.P.partitioned_cue(a, atom))
            self.assertEqual(A.partitioned_cue(a, atom), A.partitioned_cue(b, atom))
        for atom in range(123):
            support = dict(A.B.active_cue(A.partitioned_cue(b, atom), 128))
            self.assertEqual(len(support), 4)
            self.assertTrue(all(i < 88 if atom < 51 else i >= 88 for i in support))
        with self.assertRaises(ValueError): A.partitioned_cue(a, 75)

    def test_wrapper_all_arms_and_wrong_configuration(self):
        for arm in A.ARMS:
            obj = A.Memory(arm); raw = obj.checkpoint()
            self.assertEqual(A.Memory.restore(raw).checkpoint(), raw)
            self.assertEqual(len(raw), 7 + len(obj.inner.checkpoint()))
            self.assertLessEqual(len(raw), 16384)
            for bad in (raw[:-1], raw+b"x", b"X"+raw[1:], raw[:6]+b"\xff"+raw[7:], bytearray(raw)):
                with self.assertRaises(ValueError): A.Memory.restore(bad)
        raw = A.Memory("base8").checkpoint()
        with self.assertRaises(ValueError): A.Memory.restore(raw[:6]+bytes([2])+raw[7:])

    def test_scope_cleanup_and_no_observe_outside_scope(self):
        obj = A.Memory("base8"); cue, obs, read = A.C.cue_for, A.C.observe, A.C.read
        with self.assertRaises(RuntimeError): obj.observe(A.S.Key("alix", "at"), "bay", 13)
        with self.assertRaisesRegex(ValueError, "planted"):
            with obj.scope(NS(), lambda _: None):
                with self.assertRaises(RuntimeError):
                    with obj.scope(NS(), lambda _: None): pass
                raise ValueError("planted")
        self.assertFalse(A._active)
        self.assertIsNone(obj._tapes)
        self.assertEqual((A.C.cue_for, A.C.observe, A.C.read), (cue, obs, read))

    def planted_transaction(self, arm="guard8", change=True, weak_target=False, force_fail=False):
        obj = A.Memory(arm); state = obj.bank
        obj.inner.bank = A.C.State(state.values, state.atoms, 4, bytes([7])+state.seen[1:])
        raw = obj.checkpoint(); rows=[]; audit=A.costs()
        coordinate = A.B.active_cue(A.partitioned_cue(obj.bank, 0), 128)[0][0]
        key = A.S.Key("boris", "at"); code=A.G.SCHEMA.encode(key, "court")
        def proposal(candidate, *_args, **kwargs):
            s=candidate.bank; values=list(s.values)
            if change: values[coordinate] += 1
            candidate.bank=A.C.State(tuple(values), s.atoms, 4, s.seen)
            kwargs["audit"]["observations"] += 1
            kwargs["audit"]["endpoint_samples"] += 123  # planted paid proposal
        def read(s, atom, _tape):
            count = 5000 if atom < 3 or code >> (atom % 3) & 1 else 3000
            if weak_target and atom not in range(3): count=4032
            return A.M.Readout(A.M.classify(count, 8192), count, 8192, "planted")
        tapes=NS(read=lambda:b"fake")
        real_check=A.protection_check
        with patch.object(A.D.Memory, "observe", proposal), patch.object(A.C, "read", side_effect=read), \
             patch.object(A, "protection_check", side_effect=(lambda p,d:(True,False)) if force_fail else real_check):
            with obj.scope(tapes, rows.append): obj.observe(key, "court", 1, tapes=tapes, audit=audit)
        return obj,raw,rows,audit

    def test_nontrivial_guard_commit_and_paid_checks(self):
        obj,raw,rows,cost=self.planted_transaction()
        self.assertTrue(obj.last_admitted)
        self.assertNotEqual(raw,obj.checkpoint())
        self.assertEqual(cost["target_checks"],6)
        self.assertGreater(cost["guard_reads"],0)
        self.assertEqual(cost["endpoint_samples"],123+8192*(cost["guard_reads"]+6))
        self.assertEqual(cost["guard_cutoff_evaluations"],8*cost["guard_reads"])

    def test_guard_failure_keeps_full_checkpoint_and_still_checks_targets(self):
        obj,raw,rows,cost=self.planted_transaction(force_fail=True)
        self.assertFalse(obj.last_admitted)
        self.assertEqual(raw,obj.checkpoint())
        self.assertEqual(cost["target_checks"],6)
        self.assertEqual(cost["rejected_observations"],1)
        self.assertTrue(rows[-1]["failed_protected_atoms"])

    def test_whole_value_acquisition_rejects_and_disjoint_needs_no_reads(self):
        obj,raw,rows,cost=self.planted_transaction(change=False,weak_target=True)
        self.assertEqual(raw,obj.checkpoint())
        self.assertFalse(obj.last_admitted)
        self.assertEqual(cost["guard_reads"],0)
        self.assertEqual(cost["target_checks"],6)
        self.assertEqual(sum(r["kind"]=="structural_protection" for r in rows),3)

    def test_reject_all_is_paid_and_base_has_no_guard(self):
        for arm in ("base8","base24","reject8"):
            obj,raw,rows,cost=self.planted_transaction(arm=arm)
            self.assertEqual(cost["endpoint_samples"],123)
            self.assertEqual(cost["guard_reads"],0)
            self.assertEqual(cost["target_checks"],0)
            self.assertEqual(obj.checkpoint()==raw,arm=="reject8")

    def test_real_bank_candidate_wiring_under_fake_primitive_calls(self):
        key=A.S.Key("alix","at"); code=5
        def read(s,atom,_):
            target=bool(code>>(atom%3)&1); p=5000 if target else 3000
            return A.M.Readout(target if s.known(atom) else None,p,8192,"planted")
        def write(values,cue,observed,_words,enabled):
            values=tuple(v+s*(100 if observed else -100) for v,s in zip(values,cue,strict=True))
            return A.B.WriteResult(values,4,4,4,0,4*2*A.R.TRIALS)
        tapes=NS(read=lambda:b"f",training=lambda _:((b"f",)*4,)*8)
        for arm in A.ARMS[:-1]:
            obj=A.Memory(arm); raw=obj.checkpoint(); cost=A.costs(); rows=[]
            with patch.object(A.R,"checked_tape"),patch.object(A.C,"read",side_effect=read),patch.object(A.B,"write",side_effect=write):
                with obj.scope(tapes,rows.append):obj.observe(key,"court",13,tapes=tapes,audit=cost)
            self.assertEqual(sum(r["kind"]=="bit_write" for r in rows),6)
            self.assertEqual(cost["proposals"],48)
            self.assertEqual(obj.last_admitted,arm!="reject8")
            self.assertEqual(A.Memory.restore(obj.checkpoint()).checkpoint(),obj.checkpoint())
            if arm=="reject8":self.assertEqual(obj.checkpoint(),raw)
            else:self.assertEqual(obj.inner.slots[0],(0,13))

    def test_actual_ring_matches_last_admitted_reference(self):
        def fake(s,atom,_target,*args,**kwargs):
            seen=bytearray(s.seen);seen[atom//8]|=1<<(atom%8)
            new=A.C.State(s.values,s.atoms,s.support,bytes(seen))
            return A.C.Observation(new,"acquire",None,0,0,0,0,0,new.seen!=s.seen,0,0,0)
        tapes=NS(read=lambda:b"f",training=lambda _:())
        for arm,h in (("base8",8),("base24",24)):
            obj=A.Memory(arm); admitted=[]
            with patch.object(A.P,"checked_observe",side_effect=fake):
                for tick,key,value in E.events(0):
                    with obj.scope(tapes,lambda _:None):obj.observe(key,value,tick,tapes=tapes,audit=A.costs())
                    admitted.append((A.G.SCHEMA.index(key),tick))
                    stored=sorted((x for x in obj.slots if x[0]!=65535),key=lambda x:x[1])
                    self.assertEqual(stored,admitted[-h:])
                    self.assertEqual(A.Memory.restore(obj.checkpoint()).checkpoint(),obj.checkpoint())
            address=obj.inner._address(0,13,A.costs())
            self.assertEqual(address is not None,h==24)

    def test_learner_does_not_call_evaluator_or_store_old_labels(self):
        tree=ast.parse(Path(A.__file__).read_text())
        attrs={n.attr for n in ast.walk(tree) if isinstance(n,ast.Attribute)}
        self.assertFalse(attrs & {"mean","truth_margin","state_audit","query_diagnosis","events"})
        obj=A.Memory("guard24")
        self.assertEqual(set(obj.__dict__),{"arm","inner","last_admitted","_tapes","_emit"})


class DriverTests(unittest.TestCase):
    class FakeMemory(A.Memory):
        def __init__(self,arm):
            self.arm=arm;self.inner=A.D.Memory(A.G.configuration("kv"));self.last_admitted=None
            self._tapes=self._emit=None
        @classmethod
        def restore(cls,raw):
            obj=cls(A.ARMS[raw[6]]);obj.inner=A.D.Memory.restore(raw[7:]);return obj
        def observe(self,key,value,at,*,tapes=None,audit=None):
            candidate=A.D.Memory.restore(self.inner.checkpoint());candidate.observe(key,value,at,audit=audit)
            self.last_admitted=self.arm!="reject8"
            if self.last_admitted:self.inner=candidate
            audit["admitted_observations" if self.last_admitted else "rejected_observations"]+=1

    def test_new_fixed_census_and_gold(self):
        ids=[E.identity(l,a,t,k,key,at) for l in (0,1) for a in A.ARMS for t,k,key,at,_,_ in E.operations(l)]
        self.assertEqual((len(ids),len(set(ids))),(624,624))
        for l in (0,1):
            ops=list(E.operations(l));self.assertEqual(Counter(x[1] for x in ops),{"observe":24,"query":28})
            self.assertNotEqual(E.events(l)[12:17],B6.E.events(l)[12:17])
            self.assertNotEqual(E.events(l)[12:17],A.G.events(l)[12:17])
            self.assertEqual(sum(k.subject=="box" for _,k,_ in E.events(l)),1)
            for tick,kind,key,at,_,_ in ops:
                if kind=="query":self.assertTrue([v for t,k,v in E.events(l) if t<=tick and k==key and (at is None or t<=at)])

    def run_fake(self,emit,sealed):
        with patch.object(A,"Memory",self.FakeMemory),patch.object(E,"geometry",return_value={}), \
             patch.object(A.D.Tapes,"tape",side_effect=AssertionError("no fake-driver tapes")), \
             patch.object(E.shutil,"disk_usage",return_value=NS(free=100*1024**3)),redirect_stdout(io.StringIO()):
            E.execute(NS(emit=emit,finish=sealed.append))

    def test_full_driver_and_refusal_control_scored(self):
        rows=[];sealed=[];self.run_fake(rows.append,sealed)
        s=sealed[0];self.assertEqual(s["counts"],E.EXPECTED)
        self.assertEqual(len([r for r in rows if r["kind"]=="complete"]),624)
        for a in A.ARMS:
            self.assertEqual(s["arms"][a]["queries"],56)
            self.assertEqual(s["arms"][a]["correct"],0 if a=="reject8" else 56)
            self.assertEqual(s["arms"][a]["costs"]["observations"],48)
        self.assertEqual(s["arms"]["reject8"]["costs"]["rejected_observations"],48)

    def test_failed_complete_preserves_partial_unknown_cost(self):
        rows=[];sealed=[]
        def emit(r):
            if r["kind"]=="complete":raise OSError("planted complete")
            rows.append(r)
        with self.assertRaisesRegex(OSError,"planted complete"):self.run_fake(emit,sealed)
        self.assertEqual(sealed[0]["counts"],{"observations":0,"queries":0})
        self.assertFalse(sealed[0]["failed_operations"][0]["complete_cost_known"])

    def test_disk_stop_preserves_denominators(self):
        sealed=[]
        with patch.object(E.shutil,"disk_usage",return_value=NS(free=0)),self.assertRaisesRegex(RuntimeError,"wall/disk"):
            E.execute(NS(emit=lambda _:None,finish=sealed.append))
        self.assertEqual(sealed[0]["expected"],E.EXPECTED)


class FormalSourceTests(unittest.TestCase):
    def test_exact_assembly_and_no_compiler(self):
        root=Path(__file__).resolve().parents[4]
        b1=(root/L.B1_PATH).read_bytes();b3=(root/L.B3_PATH).read_bytes()
        b7=Path(__file__).with_name("ProtectedAdmission.lean").read_bytes()
        output,names=L.assemble(b1,b3,b7)
        inherited,_=L.B3.assemble(b1,b3)
        self.assertTrue(output.startswith(inherited+b"\n"))
        self.assertEqual(len(names),len(set(names)))
        self.assertEqual(len(L.OWNED),16)
        for forbidden in ("\nsorry\n","\naxiom planted : False\n","\n#eval 1\n"):
            with self.assertRaises(ValueError):L.source_check(b7.decode()+forbidden)
        with self.assertRaises(ValueError):L.assemble(b1,b3+b" ",b7)

    def test_all_53_synthetic_axioms_required(self):
        specs=((L.B1.NAMESPACE,L.B1.OWNED),(L.B3.NAMESPACE,L.B3.OWNED),(L.NAMESPACE,L.OWNED))
        lines=[f"'{ns}.{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" for ns,names in specs for name in names]
        text="\n".join(lines)
        self.assertEqual(len(L.parse_axioms(text)),53)
        for bad in ("\n".join(lines[:-1]),text+"\n"+lines[-1],text.replace("propext","sorryAx",1)):
            with self.assertRaises(ValueError):L.parse_axioms(bad)


if __name__=="__main__":unittest.main()

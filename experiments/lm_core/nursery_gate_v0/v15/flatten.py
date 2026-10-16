#!/usr/bin/env python3
"""Generate a FLAT, single-class version of a nursery learner (default learners_v014_dev.V014q3k).

Every method version reachable from the learner's entry points (episode, sleep, respond, plus anything the harness
calls) becomes one explicitly named method `<name>__<DefiningClass>` of ONE class with no learner base classes:
  - `super().<m>(...)` inside a method of class K  ->  `self.<m>__<next class after K in the MRO that defines m>(...)`
  - `<expr>.<m>(self, ...)` where <expr> evaluates (in the method's own module) to a class  ->  `self.<m>__<D>(...)`,
    D the class that defines m in <expr>'s MRO (this is how the legacy wrappers skip layers)
  - module-level names are qualified by their source module (`M_<module>.<name>`), so monkey-patched helpers (the gated
    langevin wrappers) resolve exactly as before.
The live binding of each name (`episode = episode__<first in MRO>`) and every class attribute are emitted, so the flat
class accepts the legacy learner's instance state unchanged. Unreached method versions are left out.
Behaviour should be identical by construction; equivalence/replay_flat.py checks it step by step.
argv: [CLASS_SPEC (default learners_v014_dev:V014q3k)] [OUT (default v15/learner_flat.py)]"""
import ast, dis, importlib, inspect, os, sys, textwrap, types  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path.insert(0, V09)
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
import suites_v013  # noqa: E402,F401  (path setup + module-level patches, as in the harness)
import learners_v014_dev  # noqa: E402,F401

ENTRY = ("episode", "sleep", "respond", "state", "write", "engage", "key_match", "observe", "slow_accuracy", "_regs",
         "crm_key", "depress", "address", "_free_register", "_archive")


def load(spec):
    mod, cls = spec.split(":")
    return getattr(importlib.import_module(mod), cls)


def defining_class(cls, name, mro_cache=None):
    for k in cls.__mro__:
        if name in k.__dict__:
            return k
    return None


def func_of(k, name):
    v = k.__dict__[name]
    return v.__func__ if isinstance(v, (staticmethod, classmethod)) else v


def global_loads(code):
    out = set()
    for ins in dis.get_instructions(code):
        if ins.opname in ("LOAD_GLOBAL", "LOAD_NAME"):
            out.add(ins.argval)
    for c in code.co_consts:
        if isinstance(c, types.CodeType):
            out |= global_loads(c)
    return out


class Rewriter(ast.NodeTransformer):
    def __init__(self, gen, K, fn):
        self.gen, self.K, self.fn = gen, K, fn
        self.glob = global_loads(fn.__code__)
        self.mod = fn.__module__

    def _call(self, node, attr):
        args = [self.visit(a) for a in node.args[1:]]
        kws = [self.visit(k) for k in node.keywords]
        return ast.copy_location(ast.Call(func=ast.Attribute(value=ast.Name("self", ast.Load()), attr=attr,
                                                             ctx=ast.Load()), args=args, keywords=kws), node)

    def visit_Call(self, node):
        f = node.func
        # super().m(...)
        if (isinstance(f, ast.Attribute) and isinstance(f.value, ast.Call) and isinstance(f.value.func, ast.Name)
                and f.value.func.id == "super" and not f.value.args):
            if self.K == "FN":
                raise RuntimeError(f"super() inside plain function {self.fn.__name__}")
            target = self.gen.next_after(self.K, f.attr)
            node.args = [ast.Name("self", ast.Load())] + list(node.args)        # _call drops the first arg
            return self._call(node, self.gen.mname(f.attr, target))
        self_first = node.args and isinstance(node.args[0], ast.Name) and node.args[0].id == "self"
        if isinstance(f, ast.Attribute) and self_first:
            # type(self).m(self, ...)
            if (isinstance(f.value, ast.Call) and isinstance(f.value.func, ast.Name) and f.value.func.id == "type"
                    and len(f.value.args) == 1 and isinstance(f.value.args[0], ast.Name) and f.value.args[0].id == "self"):
                return self._call(node, f.attr)
            # <expr>.m(self, ...) with <expr> a class (evaluated in the method's own module, BEFORE any rewriting)
            obj = self.gen.eval_static(f.value, self.fn)
            if isinstance(obj, type):
                D = defining_class(obj, f.attr)
                if D is not None and (callable(D.__dict__[f.attr]) or isinstance(D.__dict__[f.attr], (staticmethod, classmethod))):
                    return self._call(node, self.gen.mname(f.attr, D))
        # plain function called with self first (e.g. the saved original TwoSystemEP.address)
        if (isinstance(f, ast.Name) and self_first and f.id in self.fn.__globals__
                and isinstance(self.fn.__globals__[f.id], types.FunctionType)):
            return self._call(node, self.gen.fname(self.fn.__globals__[f.id]))
        self.generic_visit(node)
        return node

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load) and node.id in self.glob and node.id in self.fn.__globals__ \
                and node.id not in ("self",):
            return ast.copy_location(ast.Attribute(value=ast.Name(self.gen.modalias(self.mod), ast.Load()),
                                                   attr=node.id, ctx=ast.Load()), node)
        return node


class Gen:
    def __init__(self, cls):
        self.cls = cls
        self.mro = [k for k in cls.__mro__ if k is not object]
        self.done = {}
        self.queue = []
        self.mods = {}

    def modalias(self, mod):
        a = "M_" + mod.replace(".", "_")
        self.mods[a] = mod
        return a

    def tag(self, K):
        return K.__name__ if K in self.mro else f"{K.__module__.replace('.', '_')}_{K.__name__}"

    def mname(self, name, K):
        self.want(K, name)
        return f"{name}__{self.tag(K)}"

    def fname(self, fobj):
        key = ("FN", fobj)
        if key not in self.done and key not in self.queue:
            self.queue.append(key)
        return f"fn__{fobj.__module__.replace('.', '_')}__{fobj.__name__}"

    def next_after(self, K, name):
        i = self.mro.index(K)
        for k in self.mro[i + 1:]:
            if name in k.__dict__:
                return k
        raise RuntimeError(f"super().{name} from {K.__name__}: no next definition")

    def eval_static(self, node, fn):
        try:
            return eval(compile(ast.Expression(node), "<expr>", "eval"), fn.__globals__, {})
        except Exception:
            return None

    def want(self, K, name):
        key = (K, name)
        if key not in self.done and key not in self.queue:
            self.queue.append(key)

    def build(self):
        for name in ENTRY:
            D = defining_class(self.cls, name)
            if D is not None:
                self.want(D, name)
        while self.queue:
            K, name = self.queue.pop(0)
            if (K, name) in self.done:
                continue
            fn = name if K == "FN" else func_of(K, name)
            src = textwrap.dedent(inspect.getsource(fn))
            tree = ast.parse(src)
            fdef = tree.body[0]
            if isinstance(fdef, (ast.FunctionDef, ast.AsyncFunctionDef)):
                fdef.decorator_list = []
            rw = Rewriter(self, K, fn)
            fdef = rw.visit(fdef)
            ast.fix_missing_locations(fdef)
            # follow self.<m>(...) calls: their live versions are needed too
            for n in ast.walk(fdef):
                if (isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == "self"):
                    D = defining_class(self.cls, n.attr)
                    if D is not None and callable(func_of(D, n.attr)) and not isinstance(D.__dict__[n.attr], (property, type)):
                        self.want(D, n.attr)
            fdef.name = self.fname(fn) if K == "FN" else f"{name}__{self.tag(K)}"
            try:
                fsrc, fln = inspect.getsourcelines(fn)
                where = f"{inspect.getsourcefile(fn).split('/nursery_gate_v0/')[-1]}:{fln}"
            except Exception:
                where = "?"
            self.done[(K, name)] = (fdef, where, False if K == "FN" else isinstance(K.__dict__[name], staticmethod))

    def emit(self, out_path):
        lines = ['"""GENERATED by v15/flatten.py from learners_v014_dev.V014q3k: one class, no learner base classes.',
                 'Each method is one legacy method version, named <name>__<DefiningClass>; super() and ancestor calls',
                 'are resolved to explicit methods. Do not edit by hand: regenerate, then edit learner_v015.py."""',
                 "import os, sys", "_V09 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'v09')",
                 "sys.path.insert(0, _V09)", "import suites_v013  # noqa: F401,E402  (harness path setup + patches)",
                 "import learners_v014_dev  # noqa: F401,E402"]
        for a, m in sorted(self.mods.items()):
            lines.append(f"import {m} as {a}  # noqa: E402")
        lines += ["", "", f"class Flat{self.cls.__name__}:",
                  f'    """Flattened {self.cls.__name__}: {len(self.done)} method versions; MRO had {len(self.mro)} classes."""']
        lines.append("")
        def order(item):
            (K, name) = item[0]
            if K == "FN":
                return ("~fn", 0, name.__name__)
            return (name, self.mro.index(K) if K in self.mro else 999, "")
        for (K, name), (fdef, where, is_static) in sorted(self.done.items(), key=order):
            body = ast.unparse(fdef)
            label = f"function {name.__module__}.{name.__name__}" if K == "FN" else f"{name}: version of {K.__name__}"
            lines.append(f"    # {label} [{where}]")
            if is_static:
                lines.append("    @staticmethod")
            lines += ["    " + ln if ln else "" for ln in body.splitlines()]
            lines.append("")
        # live bindings
        names = sorted({n for (K, n) in self.done if K != "FN"})
        for n in names:
            D = defining_class(self.cls, n)
            if (D, n) in self.done:
                lines.append(f"    {n} = {n}__{self.tag(D)}")
        mod, cname = self.cls.__module__, self.cls.__name__
        lines += ["", "",
                  "# class attributes: the live values of the legacy class (constants and flags), copied exactly",
                  f"import {mod} as _LEGACY  # noqa: E402",
                  f"for _n in dir(_LEGACY.{cname}):",
                  "    if _n.startswith('__'):",
                  "        continue",
                  f"    _v = getattr(_LEGACY.{cname}, _n)",
                  f"    if not callable(_v) and not hasattr(Flat{cname}, _n):",
                  f"        setattr(Flat{cname}, _n, _v)"]
        open(out_path, "w").write("\n".join(lines) + "\n")
        return len(self.done)


def main():
    spec = sys.argv[1] if len(sys.argv) > 1 else "learners_v014_dev:V014q3k"
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "learner_flat.py")
    g = Gen(load(spec))
    g.build()
    n = g.emit(out)
    print(f"wrote {out}: {n} method versions from {len(g.mro)} classes; modules {sorted(g.mods.values())}")


if __name__ == "__main__":
    main()

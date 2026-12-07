"""
forge.detectors.structure — the CODE scale.

Prices structure you pay for and may not need. Each detector emits Findings
through the shared spine, so a detector result and a plate result are the
same kind of object and compose without regrade.

Every detector declares its own scope, so its tier is DERIVED rather than
hand-assigned. A detector that inspects every symbol in a module has
coverage 1 over a declared scope: FORCED-on-cut. One that samples has
coverage < 1: EMPIRICAL. Nothing here may write its own rung.
"""
import ast, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from spine import Finding

DETECTORS = []


def detector(name, kind, gating=True):
    def wrap(fn):
        fn.det_name, fn.det_kind, fn.gating = name, kind, gating
        DETECTORS.append(fn)
        return fn
    return wrap


def _symbols(tree):
    out = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                             ast.ClassDef)):
            out.append(node)
    return out


def _names_used(tree):
    return {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | \
           {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}


@detector("dead", "DEAD", gating=False)
def detect_dead(tree, src, path):
    """A definition no name in the module refers to. CONDITIONAL by nature:
    an external caller the module cannot see would refute it, so the scope
    is genuinely unbounded and the detector says so."""
    used = _names_used(tree)
    out = []
    for s in _symbols(tree):
        if s.name.startswith("_") or s.name in used:
            continue
        if any(isinstance(d, ast.Name) and d.id in ("detector",)
               for d in getattr(s, "decorator_list", [])):
            continue
        out.append(Finding(
            instrument="dead", kind="DEAD", name=s.name,
            load=float(len(s.body)), v=0.5,
            falsifier="exhibit an external caller of this symbol",
            discharged=0, scope=None, derived=True, gating=False,
            where=f"{path}:{s.lineno}"))
    return out


@detector("god_class", "GOD_CLASS")
def detect_god_class(tree, src, path, limit=12):
    """A class carrying more methods than the declared limit. The scope is
    every class in the module and all of them are inspected: coverage 1
    over a declared scope."""
    classes = [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]
    out = []
    for c in classes:
        methods = [m for m in c.body
                   if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))]
        if len(methods) > limit:
            out.append(Finding(
                instrument="god_class", kind="GOD_CLASS", name=c.name,
                load=float(len(methods)), v=0.0,
                falsifier=f"show the {len(methods)} methods cannot be "
                          f"partitioned into independently testable units",
                discharged=len(classes), scope=len(classes),
                scope_declared=True,
                where=f"{path}:{c.lineno}"))
    return out


@detector("deep_nest", "DEEP_NEST")
def detect_deep_nest(tree, src, path, limit=4):
    """Nesting depth beyond the limit. Load is the depth: each level is a
    context the reader must hold open simultaneously — the same open-
    dependency load that bounds centre-embedding in language."""
    out = []
    def depth(node, d=0):
        best = d
        for ch in ast.iter_child_nodes(node):
            nd = d + 1 if isinstance(ch, (ast.If, ast.For, ast.While,
                                          ast.With, ast.Try)) else d
            best = max(best, depth(ch, nd))
        return best
    fns = [n for n in ast.walk(tree)
           if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    for fn in fns:
        d = depth(fn)
        if d > limit:
            out.append(Finding(
                instrument="deep_nest", kind="DEEP_NEST", name=fn.name,
                load=float(d), v=0.0,
                falsifier=f"show the {d} nested contexts cannot be flattened "
                          f"by early return or extraction",
                discharged=len(fns), scope=len(fns), scope_declared=True,
                where=f"{path}:{fn.lineno}"))
    return out


@detector("bare_except", "BARE_EXCEPT")
def detect_bare_except(tree, src, path):
    """An except clause that swallows everything. Load erasure in the
    literal sense: the failure's history is discarded at the boundary."""
    handlers = [n for n in ast.walk(tree) if isinstance(n, ast.ExceptHandler)]
    out = []
    for h in handlers:
        if h.type is None:
            out.append(Finding(
                instrument="bare_except", kind="BARE_EXCEPT",
                name=f"line {h.lineno}", load=1.0, v=0.0,
                falsifier="show no exception class reaching this handler "
                          "carries information the caller needs",
                discharged=len(handlers), scope=len(handlers),
                scope_declared=True, where=f"{path}:{h.lineno}"))
    return out


@detector("unfalsifiable", "UNFALSIFIABLE")
def detect_unfalsifiable(tree, src, path):
    """A Finding or Claim constructed without a falsifier argument. This is
    the detector that polices the spine's own contract inside target code."""
    out = []
    calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call)]
    rel = [c for c in calls
           if isinstance(c.func, ast.Name) and c.func.id in ("Finding", "Claim")]
    for c in rel:
        kw = {k.arg for k in c.keywords}
        # a forwarding call -- Claim(*a, **k) -- cannot be judged from here.
        # the falsifier may be supplied entirely by the caller. firing on
        # delegation is the detector reifying its own syntactic reach.
        forwards = any(isinstance(a, ast.Starred) for a in c.args) or \
                   any(k.arg is None for k in c.keywords)
        if forwards:
            continue
        if "falsifier" not in kw and len(c.args) < 6:
            out.append(Finding(
                instrument="unfalsifiable", kind="UNFALSIFIABLE",
                name=f"line {c.lineno}", load=3.0, v=0.0,
                falsifier="show the constructed claim carries a falsifier "
                          "by position",
                discharged=len(rel) or 1, scope=len(rel) or 1,
                scope_declared=True, where=f"{path}:{c.lineno}"))
    return out


def scan(path):
    """Run every detector over one file. Returns (findings, total_load)."""
    src = open(path, encoding="utf-8").read()
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return [], 0.0
    findings = []
    for d in DETECTORS:
        findings.extend(d(tree, src, os.path.basename(path)))
    total = float(max(1, len(src.splitlines())))
    return findings, total

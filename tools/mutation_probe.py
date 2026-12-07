"""mutation_probe: a planted fault for every check at once. For each registered check, change one numeric constant at
a time (an int k to k+1, a float x to 2x+1), rerun, and record whether the verdict flips. A check that no single
mutation can flip has not shown it can fail; it is listed, not judged: some checks are honestly insensitive to
single constants (an enumeration over a whole space, say). Usage: mutation_probe.py LIBRARY_DIR [--max N]"""
import ast, inspect, os, signal, sys, textwrap

def mutants(fn, maxn):
    src = textwrap.dedent(inspect.getsource(fn))
    tree = ast.parse(src)
    fdef = tree.body[0]
    fdef.decorator_list = []
    consts = [n for n in ast.walk(fdef) if isinstance(n, ast.Constant) and type(n.value) in (int, float)
              and not isinstance(n.value, bool)]
    for k, node in enumerate(consts[:maxn]):
        old = node.value
        node.value = old + 1 if isinstance(old, int) else old * 2 + 1
        code = compile(ast.fix_missing_locations(tree), "<mutant>", "exec")
        ns = dict(fn.__globals__)
        exec(code, ns)
        yield k, old, ns[fdef.name]
        node.value = old

class Timeout(Exception): pass
def _alarm(*a): raise Timeout()

def run(f):
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(5)
    try:
        r = f(); return bool(r[0])
    except Timeout:
        return "timeout"
    except Exception:
        return "raised"
    finally:
        signal.alarm(0)

if __name__ == "__main__":
    lib = sys.argv[1]; maxn = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 12
    sys.path.insert(0, lib)
    import carrierlib.checks  # noqa: F401
    from carrierlib.core import CHECKS
    insensitive, flipped_any, n_const0 = [], 0, []
    for name, fn in sorted(CHECKS.items()):
        base = run(fn)
        ms = list(mutants(fn, maxn))
        if not ms:
            n_const0.append(name); continue
        flips = sum(run(m) != base for _, _, m in ms)
        if flips: flipped_any += 1
        else: insensitive.append((name, len(ms)))
    print("checks: %d | flipped by some single-constant mutation: %d | no numeric constant: %d | insensitive: %d"
          % (len(CHECKS), flipped_any, len(n_const0), len(insensitive)))
    print("insensitive (name, mutants tried):", insensitive)
    print("no numeric constant to mutate:", n_const0)

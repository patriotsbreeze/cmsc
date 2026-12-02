"""Check a new mock CBA file: python3 check_mock.py new_mocks/mock6.py

The file must define MOCK = [q1_dict, q2_dict] using the same fields as problems.py.
Checks: schema, reference solution passes every test, starter fails at least one,
recursion rule (no for/while/comprehensions + a function that references itself)
for recursive problems, and ids unique against problems.py.
"""
import ast, sys, runpy, pathlib
sys.setrecursionlimit(10000)
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from problems import PROBLEMS

FIELDS = {"id", "title", "topic", "exam", "q", "diff", "recursive", "fn", "desc", "example",
          "starter", "solution", "setup", "tests"}


def recursion_ok(src):
    tree = ast.parse(src)
    banned = (ast.For, ast.While, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
    if any(isinstance(n, banned) for n in ast.walk(tree)):
        return False
    return any(isinstance(fn, ast.FunctionDef) and any(isinstance(n, ast.Name) and n.id == fn.name
               for st in fn.body for n in ast.walk(st)) for fn in ast.walk(tree))


def run(src, p):
    ns = {"__name__": "solution"}
    try:
        exec(compile(src, "solution.py", "exec"), ns)
        exec(p["setup"], ns)
    except Exception as e:
        return [f"load error {e!r}"] * len(p["tests"])
    ref = {}
    exec(p["setup"], ref)
    out = []
    for call, exp, _ in p["tests"]:
        try:
            got, want = eval(call, ns), eval(exp, ref)
            out.append(True if got == want else f"{call} -> {got!r}, expected {want!r}")
        except Exception as e:
            out.append(f"{call} raised {e!r}")
    return out


errs = []
mock = runpy.run_path(sys.argv[1])["MOCK"]
_mine = {id(p) for p in mock}
existing = {p["id"] for p in PROBLEMS if p.get("exam") != mock[0].get("exam")}
assert len(mock) == 2, "MOCK must have exactly 2 problems"
for p in mock:
    missing = FIELDS - set(p)
    if missing: errs.append(f"{p.get('id')}: missing fields {missing}")
    if p.get("id") in existing: errs.append(f"{p['id']}: id already used")
    if p.get("topic") != "Mock CBA": errs.append(f"{p.get('id')}: topic must be 'Mock CBA'")
    if not any(not t[2] for t in p["tests"]): errs.append(f"{p['id']}: needs visible tests")
    if sum(1 for t in p["tests"] if t[2]) < 2: errs.append(f"{p['id']}: needs at least 2 hidden tests")
    bad = [r for r in run(p["solution"], p) if r is not True]
    if bad: errs.append(f"{p['id']}: solution fails: {bad}")
    if all(r is True for r in run(p["starter"], p)): errs.append(f"{p['id']}: starter passes all tests")
    if p["recursive"] and not recursion_ok(p["solution"]): errs.append(f"{p['id']}: solution breaks recursion rule")
if [p["q"] for p in mock] != [1, 2]: errs.append("q must be 1 then 2")
if [p["recursive"] for p in mock] != [False, True]: errs.append("Q1 must be the class problem, Q2 the recursive one")
print("\n".join(errs) if errs else "OK")
sys.exit(1 if errs else 0)

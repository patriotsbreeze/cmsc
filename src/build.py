"""Verify every problem with CPython, then write index.html.

Checks per problem:
  - reference solution passes every test
  - starter code fails at least one test (so stubs can't be 'Accepted')
  - recursion problems: reference solution passes the loop/self-call rule
Run: python3 exam_prep/cba3_judge/build.py
"""
import json, re, sys, pathlib
sys.setrecursionlimit(10000)
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from problems import PROBLEMS


def strip_py(src):
    src = re.sub(r'("""|\'\'\')[\s\S]*?\1', '""', src)
    src = re.sub(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', '""', src)
    return re.sub(r'#.*$', '', src, flags=re.M)


def recursion_ok(src):
    import ast
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return False
    banned = (ast.For, ast.While, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
    if any(isinstance(n, banned) for n in ast.walk(tree)):
        return False
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef):
            if any(isinstance(n, ast.Name) and n.id == fn.name for stmt in fn.body for n in ast.walk(stmt)):
                return True
    return False


def run(src, p):
    ns = {"__name__": "__main__"}
    try:
        exec(compile(src, "solution.py", "exec"), ns)
        exec(p["setup"], ns)
    except Exception as e:
        return [False] * len(p["tests"])
    out = []
    for call, exp, _ in p["tests"]:
        try:
            out.append(eval(call, ns) == eval(exp, ns))
        except Exception:
            out.append(False)
    return out


errors = []
ids = set()
for p in PROBLEMS:
    assert p["id"] not in ids, p["id"]; ids.add(p["id"])
    assert any(not t[2] for t in p["tests"]), f'{p["id"]}: no visible tests'
    sol = run(p["solution"], p)
    if not all(sol):
        errors.append(f'{p["id"]}: solution fails tests {[i for i, ok in enumerate(sol) if not ok]}')
    if all(run(p["starter"], p)):
        errors.append(f'{p["id"]}: starter passes all tests')
    if p["recursive"] and not recursion_ok(p["solution"]):
        errors.append(f'{p["id"]}: solution breaks recursion rule')
    if p["recursive"] and recursion_ok(p["starter"]):
        errors.append(f'{p["id"]}: starter passes recursion rule')

if errors:
    print("\n".join(errors)); sys.exit(1)

data = [dict(p, tests=[list(t) for t in p["tests"]]) for p in PROBLEMS]
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
html = (HERE / "template.html").read_text().replace("__PROBLEMS_JSON__", blob)
(HERE / "index.html").write_text(html)
# local preview with the same skeleton the artifact host adds
(HERE / "preview.html").write_text('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light}body{margin:0;font:14px system-ui}img{max-width:100%}[hidden]{display:none!important}</style></head><body>' + html + '</body></html>')
print(f"OK: {len(PROBLEMS)} problems verified, wrote index.html ({len(html)//1024} KB)")

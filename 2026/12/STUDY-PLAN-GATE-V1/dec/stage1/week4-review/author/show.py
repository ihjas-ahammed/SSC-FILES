"""python3 author/show.py d1 [name ..]: print the questions of one file with their twins."""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine                       # noqa: E402

importlib.import_module(sys.argv[1])
sp = engine.Spread(1)
for name, d in engine.Q.items():
    if len(sys.argv) > 2 and name not in sys.argv[2:]:
        continue
    for tag, args in (("", d["args"]), ("t", d["twin"])):
        try:
            r = engine.make(d["kind"], name, d["fn"], args, sp)
        except (Exception, SystemExit) as e:
            print("!!", name + tag, type(e).__name__, e, file=sys.stderr)
            continue
        print("##", name + tag, d["kind"], d["label"], "KEY", r["key"])
        if "-q" in sys.argv:
            continue
        print(r["stem"], *("%s %s" % ("(%s)" % l, t) for l, t in r["opts"]), "H: " + r["hint"], "S: " + r["sol"], sep="\n")
print({k: v for k, v in sp.n.items()})
for k, qs in engine.PAPER.items():
    sp = engine.Spread(k)
    for d in qs:
        try:
            r = engine.make("MCQ", d["name"], d["fn"], d["args"], sp)
        except (Exception, SystemExit) as e:
            print("!!", d["name"], type(e).__name__, e, file=sys.stderr)
            continue
        print("## paper", k, d["name"], r["key"])
        print(r["stem"], *("%s %s" % ("(%s)" % l, t) for l, t in r["opts"]), "S: " + r["sol"], sep="\n")

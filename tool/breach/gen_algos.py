"""Builds assets/breach/algo_rooms.json from the algos_*.py batches.
Usage (from game/):  py tool/breach/gen_algos.py assets/breach
"""
import glob
import importlib
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import algo_lib  # noqa: E402

for f in sorted(glob.glob(os.path.join(HERE, "algos_*.py"))):
    importlib.import_module(os.path.splitext(os.path.basename(f))[0])

probs = algo_lib.PROBLEMS
ids = [p["id"] for p in probs]
dupes = {i for i in ids if ids.count(i) > 1}
assert not dupes, dupes

with ThreadPoolExecutor(8) as ex:
    probs = list(ex.map(algo_lib.compute_expected, probs))

for p in probs:
    outs = [t["expected"] for t in p["tests"]]
    assert len(p["tests"]) >= 4, p["id"]
    assert len(set(outs)) > 1, f"{p['id']}: every test has the same answer"

out = os.path.join(sys.argv[1], "algo_rooms.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(probs, f, indent=2, ensure_ascii=False)
print(f"wrote {len(probs)} rooms to {out}")

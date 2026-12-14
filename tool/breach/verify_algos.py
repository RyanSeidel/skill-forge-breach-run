"""Checks every code room in a JSON file: the solution must pass every test and
the starter must fail at least one, in Python and C++ (MSVC).
Usage: py tool/breach/verify_algos.py assets/breach/algo_rooms.json [id-substring]
"""
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

VCVARS = r"C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat"
rooms = json.load(open(sys.argv[1], encoding="utf-8"))
if len(sys.argv) > 2:
    rooms = [r for r in rooms if sys.argv[2] in r["id"]]


def norm(s):
    return "\n".join(l.rstrip() for l in s.replace("\r\n", "\n").split("\n")).strip()


def check(job):
    room, lang, kind = job
    L = room["languages"][lang]
    src = L["prelude"] + "\n" + L[kind] + "\n\n" + L["driver"] + "\n"
    with tempfile.TemporaryDirectory() as d:
        if lang == "python":
            f = os.path.join(d, "main.py")
            open(f, "w", encoding="utf-8").write(src)
            cmd = [sys.executable, "-I", f]
        else:
            f = os.path.join(d, "main.cpp")
            open(f, "w", encoding="utf-8").write(src)
            exe = os.path.join(d, "main.exe")
            bat = os.path.join(d, "b.bat")
            open(bat, "w").write(f'@echo off\r\ncall "{VCVARS}" >nul\r\ncl /nologo /EHsc /O2 /std:c++17 /W1 "{f}" /Fe:"{exe}" /Fo:"{d}\\\\"\r\n')
            p = subprocess.run(["cmd.exe", "/d", "/c", bat], capture_output=True, text=True, cwd=d)
            if p.returncode != 0:
                if kind == "starter":
                    return (room["id"], lang, kind, True, "starter does not compile (ok)")
                return (room["id"], lang, kind, False, "COMPILE FAIL\n" + p.stdout[-1500:])
            cmd = [exe]
        passed, notes = 0, []
        for t in room["tests"]:
            try:
                p = subprocess.run(cmd, input=t["input"] + "\n", capture_output=True, text=True, timeout=10, cwd=d)
                ok = p.returncode == 0 and norm(p.stdout) == norm(t["expected"])
                if not ok and kind == "solution":
                    notes.append(f"  in={t['input']!r}\n  want={t['expected']!r}\n  got={p.stdout.strip()!r} {p.stderr.strip()[-300:]}")
            except subprocess.TimeoutExpired:
                ok = False
                notes.append(f"  in={t['input']!r} TIMEOUT")
            passed += ok
    n = len(room["tests"])
    good = passed == n if kind == "solution" else passed < n
    return (room["id"], lang, kind, good, f"{passed}/{n}" + ("\n" + "\n".join(notes) if notes and not good else ""))


jobs = [(r, lang, kind) for r in rooms for lang in r["languages"] for kind in ("solution", "starter")]
bad = 0
with ThreadPoolExecutor(6) as ex:
    for rid, lang, kind, good, msg in ex.map(check, jobs):
        if not good:
            bad += 1
        if not good or "-v" in sys.argv:
            print(f"{'OK ' if good else 'BAD'} {rid:34} {lang:6} {kind:8} {msg}")
print(f"checked {len(jobs)} ({len(rooms)} rooms), problems: {bad}")

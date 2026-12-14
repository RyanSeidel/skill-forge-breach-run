"""Runs every code room's reference solution (and starter) against its tests."""
import json, os, subprocess, sys, tempfile

VCVARS = r"C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat"
data = json.load(open(sys.argv[1], encoding="utf-8"))
bosses = json.load(open(sys.argv[2], encoding="utf-8"))
rooms = data + [s for b in bosses for s in b["stages"] if s["type"] == "code"]

def norm(s):
    return "\n".join(l.rstrip() for l in s.replace("\r\n", "\n").split("\n")).strip()

def run_tests(cmd, tests, cwd):
    res = []
    for t in tests:
        inp = t["input"] if t["input"].endswith("\n") else t["input"] + "\n"
        p = subprocess.run(cmd, input=inp, capture_output=True, text=True, timeout=10, cwd=cwd)
        res.append(p.returncode == 0 and norm(p.stdout) == norm(t["expected"]))
    return res

def build(lang, body, room, d):
    L = room["languages"][lang]
    src = L["prelude"] + "\n" + body + "\n\n" + L["driver"] + "\n"
    if lang == "python":
        f = os.path.join(d, "main.py"); open(f, "w", encoding="utf-8").write(src)
        return [sys.executable, f]
    f = os.path.join(d, "main.cpp"); open(f, "w", encoding="utf-8").write(src)
    exe = os.path.join(d, "main.exe")
    bat = os.path.join(d, "b.bat")
    open(bat, "w").write(f'@echo off\r\ncall "{VCVARS}" >nul\r\ncl /nologo /EHsc /O2 /std:c++17 /W1 "{f}" /Fe:"{exe}" /Fo:"{d}\\\\"\r\n')
    p = subprocess.run(["cmd.exe", "/d", "/c", bat], capture_output=True, text=True, cwd=d)
    if p.returncode != 0:
        print("   COMPILE FAIL:", p.stdout[-600:])
        return None
    return [exe]

bad = 0
for room in rooms:
    for lang in room["languages"]:
        for kind in ("solution", "starter"):
            with tempfile.TemporaryDirectory() as d:
                cmd = build(lang, room["languages"][lang][kind], room, d)
                if cmd is None:
                    bad += 1; continue
                r = run_tests(cmd, room["tests"], d)
            ok = all(r) if kind == "solution" else not all(r)
            if not ok: bad += 1
            print(f"{'OK ' if ok else 'BAD'} {room['id']:22} {lang:6} {kind:8} {sum(r)}/{len(r)}")
print("problems:", bad)

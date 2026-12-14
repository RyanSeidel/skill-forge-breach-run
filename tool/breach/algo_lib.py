"""Shared pieces for the algorithm code rooms (assets/breach/algo_rooms.json).

Each problem gives its reference solution in Python and C++, a one-line
driver per language, and test inputs. Expected outputs are computed by
running the Python reference; verify_code.py then checks the C++ one gives
the same answers. Starters and half-code are derived automatically.
"""
import re
import subprocess
import sys

PY_PRE = r'''import sys, math, heapq, bisect, collections, functools, itertools
from collections import deque, defaultdict, Counter
from functools import lru_cache
from typing import List, Optional, Dict, Set, Tuple

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

_LINES = sys.stdin.read().split('\n')

def _line(i):
    return _LINES[i].rstrip('\r') if i < len(_LINES) else ''

def _words(i):
    return _line(i).split()

def _ints(i):
    return [int(x) for x in _words(i)]

def _int(i):
    return int(_words(i)[0])

def _num(i):
    return float(_words(i)[0])

def _rows(start):
    out, i = [], start
    while i < len(_LINES) and _line(i).strip():
        out.append(_line(i))
        i += 1
    return out

def _grid(start):
    return [[int(x) for x in r.split()] for r in _rows(start)]

def _cgrid(start):
    return [list(r.strip()) for r in _rows(start)]

def _blist(vals):
    head = cur = ListNode()
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return head.next

def _plist(node):
    out = []
    while node and len(out) <= 10000:
        out.append(str(node.val))
        node = node.next
    return ' '.join(out) if out else 'empty'

def _btree(i):
    toks = _words(i)
    if not toks or toks[0] == 'null':
        return None
    root = TreeNode(int(toks[0]))
    q, k = deque([root]), 1
    while q and k < len(toks):
        n = q.popleft()
        for side in ('left', 'right'):
            if k < len(toks):
                if toks[k] != 'null':
                    c = TreeNode(int(toks[k]))
                    setattr(n, side, c)
                    q.append(c)
                k += 1
    return root

def _ptree(root):
    if not root:
        return 'empty'
    out, q = [], deque([root])
    while q:
        n = q.popleft()
        if n:
            out.append(str(n.val))
            q.append(n.left)
            q.append(n.right)
        else:
            out.append('null')
    while out[-1] == 'null':
        out.pop()
    return ' '.join(out)

def _find(root, v):
    while root and root.val != v:
        root = root.left if v < root.val else root.right
    return root

def _s(x):
    if isinstance(x, bool):
        return 'true' if x else 'false'
    if isinstance(x, float):
        return f'{x:.5f}'
    return str(x)

def _out(x):
    if x is None:
        return 'null'
    if isinstance(x, (list, tuple)):
        if not x:
            return 'empty'
        if isinstance(x[0], (list, tuple)):
            return '\n'.join(' '.join(_s(v) for v in r) if r else '-' for r in x)
        return ' '.join(_s(v) for v in x)
    return _s(x)

def _sorted(v):
    return sorted(v)

def _sortall(v):
    return sorted(sorted(r) for r in v)
'''

CPP_PRE = r'''#include <iostream>
#include <sstream>
#include <iomanip>
#include <string>
#include <vector>
#include <array>
#include <list>
#include <map>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <stack>
#include <queue>
#include <deque>
#include <algorithm>
#include <numeric>
#include <functional>
#include <climits>
#include <cmath>
#include <cstdint>
#include <cctype>
#include <utility>
#include <tuple>
using namespace std;

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x = 0, ListNode* n = nullptr) : val(x), next(n) {}
};

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x = 0, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(x), left(l), right(r) {}
};

static vector<string>& _lines() {
    static vector<string> L;
    static bool done = false;
    if (!done) {
        done = true;
        string s;
        while (getline(cin, s)) {
            if (!s.empty() && s.back() == '\r') s.pop_back();
            L.push_back(s);
        }
    }
    return L;
}
static string _line(size_t i) { auto& L = _lines(); return i < L.size() ? L[i] : ""; }
static vector<string> _words(size_t i) {
    istringstream in(_line(i)); vector<string> w; string t;
    while (in >> t) w.push_back(t);
    return w;
}
static vector<int> _ints(size_t i) { vector<int> v; for (auto& t : _words(i)) v.push_back(stoi(t)); return v; }
static int _int(size_t i) { return stoi(_words(i)[0]); }
static long long _ll(size_t i) { return stoll(_words(i)[0]); }
static double _num(size_t i) { return stod(_words(i)[0]); }
static vector<string> _rows(size_t s) {
    vector<string> r; auto& L = _lines();
    for (size_t i = s; i < L.size() && L[i].find_first_not_of(" \t") != string::npos; i++) r.push_back(L[i]);
    return r;
}
static vector<vector<int>> _grid(size_t s) {
    vector<vector<int>> g;
    for (auto& row : _rows(s)) { istringstream in(row); vector<int> v; int x; while (in >> x) v.push_back(x); g.push_back(v); }
    return g;
}
static vector<vector<char>> _cgrid(size_t s) {
    vector<vector<char>> g;
    for (auto& row : _rows(s)) { vector<char> v; for (char c : row) if (c != ' ' && c != '\t') v.push_back(c); g.push_back(v); }
    return g;
}
static ListNode* _blist(const vector<int>& v) {
    ListNode head; ListNode* cur = &head;
    for (int x : v) { cur->next = new ListNode(x); cur = cur->next; }
    return head.next;
}
static string _plist(ListNode* n) {
    string r; int k = 0;
    while (n && k <= 10000) { if (k++) r += " "; r += to_string(n->val); n = n->next; }
    return k ? r : "empty";
}
static TreeNode* _btree(size_t i) {
    auto t = _words(i);
    if (t.empty() || t[0] == "null") return nullptr;
    TreeNode* root = new TreeNode(stoi(t[0]));
    queue<TreeNode*> q; q.push(root); size_t k = 1;
    while (!q.empty() && k < t.size()) {
        TreeNode* n = q.front(); q.pop();
        if (k < t.size()) { if (t[k] != "null") { n->left = new TreeNode(stoi(t[k])); q.push(n->left); } k++; }
        if (k < t.size()) { if (t[k] != "null") { n->right = new TreeNode(stoi(t[k])); q.push(n->right); } k++; }
    }
    return root;
}
static string _ptree(TreeNode* root) {
    if (!root) return "empty";
    vector<string> out; queue<TreeNode*> q; q.push(root);
    while (!q.empty()) {
        TreeNode* n = q.front(); q.pop();
        if (n) { out.push_back(to_string(n->val)); q.push(n->left); q.push(n->right); }
        else out.push_back("null");
    }
    while (out.back() == "null") out.pop_back();
    string r;
    for (size_t i = 0; i < out.size(); i++) { if (i) r += " "; r += out[i]; }
    return r;
}
static TreeNode* _find(TreeNode* root, int v) {
    while (root && root->val != v) root = v < root->val ? root->left : root->right;
    return root;
}
static string _out(bool b) { return b ? "true" : "false"; }
static string _out(char c) { return string(1, c); }
static string _out(int x) { return to_string(x); }
static string _out(long x) { return to_string(x); }
static string _out(long long x) { return to_string(x); }
static string _out(unsigned int x) { return to_string(x); }
static string _out(unsigned long long x) { return to_string(x); }
static string _out(double x) { ostringstream o; o << fixed << setprecision(5) << x; return o.str(); }
static string _out(const string& s) { return s; }
static string _out(const char* s) { return s; }
template <class T> static string _out(const vector<T>& v) {
    if (v.empty()) return "empty";
    string r;
    for (size_t i = 0; i < v.size(); i++) { if (i) r += " "; r += _out(v[i]); }
    return r;
}
template <class T> static string _out(const vector<vector<T>>& v) {
    if (v.empty()) return "empty";
    string r;
    for (size_t i = 0; i < v.size(); i++) {
        if (i) r += "\n";
        if (v[i].empty()) { r += "-"; continue; }
        for (size_t j = 0; j < v[i].size(); j++) { if (j) r += " "; r += _out(v[i][j]); }
    }
    return r;
}
template <class T> static vector<T> _sorted(vector<T> v) { sort(v.begin(), v.end()); return v; }
template <class T> static vector<vector<T>> _sortall(vector<vector<T>> v) {
    for (auto& r : v) sort(r.begin(), r.end());
    sort(v.begin(), v.end());
    return v;
}
'''

PROBLEMS = []

# ---------------------------------------------------------------- helpers

def _strip_lits(line):
    line = re.sub(r"'(\\.|[^'\\])'", "''", line)
    return re.sub(r'"(\\.|[^"\\])*"', '""', line)


def _indent(s):
    return len(s) - len(s.lstrip(' '))


def _py_blocks(code):
    """Top-level blocks: (start, end) line ranges of each def/class at indent 0."""
    lines = code.rstrip('\n').split('\n')
    starts = [i for i, l in enumerate(lines) if l.startswith(('def ', 'class '))]
    return lines, [(s, (starts[k + 1] if k + 1 < len(starts) else len(lines))) for k, s in enumerate(starts)]


def py_starter(code, note):
    lines, blocks = _py_blocks(code)
    s, e = blocks[-1]
    out = []
    if lines[s].startswith('class '):
        out.append(lines[s])
        for l in lines[s + 1:e]:
            if re.match(r'    def ', l):
                out.append(l)
                out.append('        # your code here')
                out.append('        pass')
                out.append('')
        while out and not out[-1]:
            out.pop()
    else:
        out += [lines[s], '    # your code here', '    pass']
    return (note + '\n' if note else '') + '\n'.join(out) + '\n'


def py_half(code, note):
    lines, blocks = _py_blocks(code)
    s, e = blocks[-1]
    while e > s and not lines[e - 1].strip():
        e -= 1
    body = list(range(s + 1, e))
    keep = (len(body) + 1) // 2
    cut = body[keep] if keep < len(body) else e
    ind = _indent(lines[cut]) if cut < e else 4
    out = lines[:cut] + [' ' * ind + '# ... finish the rest from here']
    return (note + '\n' if note else '') + '\n'.join(out) + '\n'


def _cpp_default(ret):
    ret = ret.strip()
    if ret == 'void':
        return None
    if ret == 'bool':
        return 'false'
    if ret == 'string':
        return '""'
    if ret.endswith('*'):
        return 'nullptr'
    if ret.startswith('vector'):
        return '{}'
    return '0'


def cpp_starter(code, note):
    lines = code.rstrip('\n').split('\n')
    tops = [i for i, l in enumerate(lines) if l and not l[0].isspace() and l.rstrip().endswith('{')]
    sig = lines[tops[-1]].rstrip()[:-1].rstrip()
    m = re.match(r'(.*?)\b(\w+)\s*\(', sig)
    ret = _cpp_default(m.group(1)) if m else None
    body = ['    // your code here'] + ([f'    return {ret};'] if ret else [])
    return (note + '\n' if note else '') + '\n'.join([sig + ' {'] + body + ['}']) + '\n'


def cpp_half(code, note):
    lines = code.rstrip('\n').split('\n')
    tops = [i for i, l in enumerate(lines) if l and not l[0].isspace() and l.rstrip().endswith('{')]
    s = tops[-1]
    e = len(lines) - 1  # closing brace of the last function
    body = list(range(s + 1, e))
    keep = (len(body) + 1) // 2
    cut = body[keep] if keep < len(body) else e
    kept = lines[:cut]
    # close what is still open
    stack = []
    for l in kept:
        t = _strip_lits(l)
        for ch in t:
            if ch == '{':
                stack.append(l.lstrip().startswith(('class ', 'struct ')))
            elif ch == '}' and stack:
                stack.pop()
    out = kept + [' ' * _indent(lines[cut]) + '// ... finish the rest from here']
    for depth in range(len(stack), 0, -1):
        is_class = stack[depth - 1]
        out.append(' ' * (4 * (depth - 1)) + ('};' if is_class else '}'))
    return (note + '\n' if note else '') + '\n'.join(out) + '\n'


def _cx(spec):
    choices, ans = [], None
    for i, c in enumerate(spec.split('|')):
        if c.startswith('*'):
            ans = i
            c = c[1:]
        choices.append(c)
    assert ans is not None, spec
    return {"choices": choices, "answer": ans}


NOTES = {
    'ListNode': ('# A ListNode has .val and .next', '// struct ListNode { int val; ListNode* next; };'),
    'TreeNode': ('# A TreeNode has .val, .left and .right', '// struct TreeNode { int val; TreeNode* left; TreeNode* right; };'),
}


def add(*, id, title, skill, d, brief, prompt, ask, why, cx, expl, hint, steps,
        py, cpp, pyd, cppd, tests, hidden, py_starter_code=None, cpp_starter_code=None,
        py_extra='', cpp_extra='', note_py=None, note_cpp=None):
    """ask: 4 clarify questions, the first two are the good ones (the app shuffles)."""
    py, cpp = py.strip('\n') + '\n', cpp.strip('\n') + '\n'
    pn = '\n'.join(v[0] for k, v in NOTES.items() if k in py)
    cn = '\n'.join(v[1] for k, v in NOTES.items() if k in cpp)
    pn = note_py if note_py is not None else pn
    cn = note_cpp if note_cpp is not None else cn
    PROBLEMS.append({
        "id": "algo-" + id, "type": "code", "title": title, "skill": skill, "difficulty": d,
        "brief": brief, "prompt": prompt, "hint": hint, "pseudocode": steps,
        "clarify": {"choices": ask, "answers": [0, 1]}, "clarifyWhy": why,
        "complexity": _cx(cx), "explanation": expl,
        "languages": {
            "python": {"prelude": PY_PRE + py_extra,
                       "starter": py_starter_code or py_starter(py, pn),
                       "halfCode": py_half(py, pn), "solution": py,
                       "driver": pyd.strip('\n') + '\n'},
            "cpp": {"prelude": CPP_PRE + cpp_extra,
                    "starter": cpp_starter_code or cpp_starter(cpp, cn),
                    "halfCode": cpp_half(cpp, cn), "solution": cpp,
                    "driver": "int main() {\n" + '\n'.join('    ' + l for l in cppd.strip('\n').split('\n')) + "\n}\n"},
        },
        "_tests": [(t, False) for t in tests] + [(t, True) for t in hidden],
    })


def compute_expected(p):
    """Run the Python reference on every test input to fill in expected output."""
    L = p["languages"]["python"]
    src = L["prelude"] + "\n" + L["solution"] + "\n\n" + L["driver"]
    tests = []
    for inp, hidden in p.pop("_tests"):
        r = subprocess.run([sys.executable, "-I", "-c", src], input=inp + "\n", capture_output=True,
                           text=True, timeout=30)
        if r.returncode != 0:
            raise RuntimeError(f"{p['id']}: reference failed on {inp!r}:\n{r.stderr[-800:]}")
        t = {"input": inp, "expected": r.stdout.strip()}
        if hidden:
            t["hidden"] = True
        tests.append(t)
    p["tests"] = tests
    return p

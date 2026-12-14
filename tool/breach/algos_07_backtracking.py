"""Backtracking."""
from algo_lib import add

add(id="letter-combinations", title="Letter Combinations of a Phone Number", skill="Backtracking", d=2,
    brief="List every word a phone number could spell.",
    prompt="Each digit 2–9 maps to letters as on a phone keypad (2 = abc, 3 = def, … 7 = pqrs, 9 = wxyz). Return every letter combination the digits could spell, in any order. If there are no digits, return an empty list.\nInput: a line of digits (it may be empty). The driver sorts your answer.",
    ask=["If there are no digits, should I return an empty list or a list holding one empty string?", "Can I return the combinations in any order?",
         "Can the same digit appear twice, like 22?", "Should I use recursion or a queue?"],
    why="Repeated digits work exactly like any other digits, and recursion vs queue is your choice. The empty case is a classic trap (empty list, not [\"\"]), and the order decides whether you must sort.",
    cx="O(n)|O(n²)|*O(4ⁿ·n)|O(n!)",
    expl="Each digit has up to 4 letters, so there are up to 4ⁿ combinations, and building each one costs n: O(4ⁿ·n).",
    hint="Build the word one digit at a time. At each digit, try each of its letters, then move on to the next digit.",
    steps="If digits is empty, return [].\nbacktrack(i, path): if i == len(digits), save path.\nOtherwise, for each letter of digits[i]: backtrack(i + 1, path + letter).\nStart with backtrack(0, \"\").",
    py='''
def letter_combinations(digits):
    if not digits:
        return []
    keys = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
    out = []

    def backtrack(i, path):
        if i == len(digits):
            out.append(path)
            return
        for ch in keys[digits[i]]:
            backtrack(i + 1, path + ch)

    backtrack(0, '')
    return out
''',
    cpp='''
void combine(const string& digits, size_t i, string& path, vector<string>& out) {
    static const string keys[] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    if (i == digits.size()) {
        out.push_back(path);
        return;
    }
    for (char ch : keys[digits[i] - '0']) {
        path.push_back(ch);
        combine(digits, i + 1, path, out);
        path.pop_back();
    }
}

vector<string> letterCombinations(const string& digits) {
    vector<string> out;
    if (digits.empty()) return out;
    string path;
    combine(digits, 0, path, out);
    return out;
}
''',
    pyd="print(_out(_sorted(letter_combinations(_line(0).strip()))))",
    cppd='auto w = _words(0);\ncout << _out(_sorted(letterCombinations(w.empty() ? "" : w[0]))) << "\\n";',
    tests=["23", "", "2"],
    hidden=["79", "22", "234"])

add(id="generate-parentheses", title="Generate Parentheses", skill="Backtracking", d=2,
    brief="List the strings you can make from n pairs of parentheses.",
    prompt="Given n, return every string of n pairs of parentheses that is well-formed: every '(' is closed by a later ')'. Any order is fine.\nInput: n. The driver sorts your answer.",
    ask=["Must every string use exactly n pairs?", "Is ')(' forbidden, so every ')' must close an earlier '('?",
         "Should I also count the strings?", "Can I generate every string and then filter?"],
    why="Counting isn't asked, and generating everything then filtering works but wastes time. Using exactly n pairs and the closing rule define which strings count.",
    cx="O(n²)|O(2ⁿ)|*O(4ⁿ/√n)|O(n!)",
    expl="The number of valid strings is the nth Catalan number, which grows like 4ⁿ/(n√n), and each takes O(n) to build: about O(4ⁿ/√n).",
    hint="Add '(' while you have some left. Add ')' only when there are more '(' than ')' so far.",
    steps="backtrack(path, open, close):\nIf len(path) == 2n, save it.\nIf open < n: add '(' and recurse.\nIf close < open: add ')' and recurse.",
    py='''
def generate_parentheses(n):
    out = []

    def backtrack(path, opened, closed):
        if len(path) == 2 * n:
            out.append(path)
            return
        if opened < n:
            backtrack(path + '(', opened + 1, closed)
        if closed < opened:
            backtrack(path + ')', opened, closed + 1)

    backtrack('', 0, 0)
    return out
''',
    cpp='''
void build(int n, int opened, int closed, string& path, vector<string>& out) {
    if ((int)path.size() == 2 * n) {
        out.push_back(path);
        return;
    }
    if (opened < n) {
        path.push_back('(');
        build(n, opened + 1, closed, path, out);
        path.pop_back();
    }
    if (closed < opened) {
        path.push_back(')');
        build(n, opened, closed + 1, path, out);
        path.pop_back();
    }
}

vector<string> generateParentheses(int n) {
    vector<string> out;
    string path;
    build(n, 0, 0, path, out);
    return out;
}
''',
    pyd="print(_out(_sorted(generate_parentheses(_int(0)))))",
    cppd='cout << _out(_sorted(generateParentheses(_int(0)))) << "\\n";',
    tests=["3", "1", "2"],
    hidden=["4", "5"])

add(id="combination-sum", title="Combination Sum", skill="Backtracking", d=2,
    brief="Find every way to pick numbers that add up to a target.",
    prompt="The candidates are distinct positive integers. Return every combination that sums to target. You may use the same number any number of times. Two combinations are the same if they use the same numbers the same number of times.\nInput: line 1 candidates, line 2 target. The driver sorts each combination and the list.",
    ask=["Can I use the same number more than once?", "Do 2+3 and 3+2 count as the same combination?",
         "Can the target be zero?", "Should I sort the candidates first?"],
    why="The target is always positive here, and sorting is a technique you choose. Reusing numbers, and whether order makes a new combination, decide what goes in the list.",
    cx="O(n·t)|O(n²)|*O(n^(t/m))|O(n!)",
    expl="With t the target and m the smallest candidate, the recursion can go t/m deep and branch up to n ways at each level: O(n^(t/m)), exponential.",
    hint="Pick candidates from index i onward, so you never go back to an earlier number. That's what stops 2+3 and 3+2 both appearing.",
    steps="backtrack(start, remaining, path):\nIf remaining == 0, save path. If remaining < 0, stop.\nFor i from start: add candidates[i] and recurse with the same i (it can be reused); then remove it.",
    py='''
def combination_sum(candidates, target):
    out = []

    def backtrack(start, remaining, path):
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] <= remaining:
                path.append(candidates[i])
                backtrack(i, remaining - candidates[i], path)
                path.pop()

    backtrack(0, target, [])
    return out
''',
    cpp='''
void search(const vector<int>& c, size_t start, int remaining, vector<int>& path, vector<vector<int>>& out) {
    if (remaining == 0) {
        out.push_back(path);
        return;
    }
    for (size_t i = start; i < c.size(); i++) {
        if (c[i] > remaining) continue;
        path.push_back(c[i]);
        search(c, i, remaining - c[i], path, out);
        path.pop_back();
    }
}

vector<vector<int>> combinationSum(const vector<int>& candidates, int target) {
    vector<vector<int>> out;
    vector<int> path;
    search(candidates, 0, target, path, out);
    return out;
}
''',
    pyd="print(_out(_sortall(combination_sum(_ints(0), _int(1)))))",
    cppd='cout << _out(_sortall(combinationSum(_ints(0), _int(1)))) << "\\n";',
    tests=["2 3 6 7\n7", "2 3 5\n8", "2\n1"],
    hidden=["1\n3", "7 3 2\n18", "5 10\n15", "3 4 5\n2"])

add(id="combination-sum-ii", title="Combination Sum II", skill="Backtracking", d=2,
    brief="Find every way to pick numbers that add up to a target, using each number at most once.",
    prompt="The candidates are positive integers and may contain repeats. Return every unique combination that sums to target, using each candidate at most once. The list must not contain the same combination twice.\nInput: line 1 candidates, line 2 target. The driver sorts each combination and the list.",
    ask=["If the list holds two 1s, can a combination use both?", "Must each combination appear only once, even when duplicates could build it twice?",
         "Can the candidates be negative?", "Do you want the combinations in a particular order?"],
    why="Every number here is positive, and the driver sorts the output. Using each copy once, and removing duplicate combinations, are exactly what make this harder than Combination Sum.",
    cx="O(n²)|O(n log n)|*O(n·2ⁿ)|O(n!)",
    expl="Each candidate is either in or out, so there are at most 2ⁿ combinations, each copied in O(n): O(n·2ⁿ), plus O(n log n) to sort first.",
    hint="Sort the candidates first. At one level of recursion, skip a number that's equal to the one before it.",
    steps="Sort candidates.\nbacktrack(start, remaining, path): if remaining == 0, save path.\nFor i from start: skip if i > start and c[i] == c[i−1]; stop if c[i] > remaining.\nAdd c[i], recurse with i + 1, then remove it.",
    py='''
def combination_sum2(candidates, target):
    candidates.sort()
    out = []

    def backtrack(start, remaining, path):
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            backtrack(i + 1, remaining - candidates[i], path)
            path.pop()

    backtrack(0, target, [])
    return out
''',
    cpp='''
void search2(const vector<int>& c, size_t start, int remaining, vector<int>& path, vector<vector<int>>& out) {
    if (remaining == 0) {
        out.push_back(path);
        return;
    }
    for (size_t i = start; i < c.size(); i++) {
        if (i > start && c[i] == c[i - 1]) continue;
        if (c[i] > remaining) break;
        path.push_back(c[i]);
        search2(c, i + 1, remaining - c[i], path, out);
        path.pop_back();
    }
}

vector<vector<int>> combinationSum2(vector<int> candidates, int target) {
    sort(candidates.begin(), candidates.end());
    vector<vector<int>> out;
    vector<int> path;
    search2(candidates, 0, target, path, out);
    return out;
}
''',
    pyd="print(_out(_sortall(combination_sum2(_ints(0), _int(1)))))",
    cppd='cout << _out(_sortall(combinationSum2(_ints(0), _int(1)))) << "\\n";',
    tests=["10 1 2 7 6 1 5\n8", "2 5 2 1 2\n5", "3\n2"],
    hidden=["1 1 1 1\n2", "4 4 2 1 4 2 2 1 3\n6", "2\n2"])

add(id="permutations", title="Permutations", skill="Backtracking", d=2,
    brief="List every ordering of some numbers.",
    prompt="The numbers are all different. Return every permutation (ordering) of them, in any order.\nInput: the numbers. The driver sorts the list of permutations.",
    ask=["Are all the numbers different?", "Can I return the permutations in any order?",
         "Can I change the input list while I work?", "Should I use the library's permutation function?"],
    why="Changing the list is your choice, and a library call misses the point of the exercise. Distinct numbers mean no duplicate orderings to remove, and the order rule decides whether you must sort.",
    cx="O(n²)|O(2ⁿ)|*O(n·n!)|O(nⁿ)",
    expl="There are n! orderings and each one takes O(n) to copy: O(n·n!).",
    hint="Fill the positions one at a time, choosing each time from the numbers not used yet.",
    steps="backtrack(path, used):\nIf len(path) == n, save a copy.\nFor each number not yet used: mark it, add it, recurse, then unmark and remove it.",
    py='''
def permute(nums):
    out = []
    used = [False] * len(nums)

    def backtrack(path):
        if len(path) == len(nums):
            out.append(path[:])
            return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True
                path.append(x)
                backtrack(path)
                path.pop()
                used[i] = False

    backtrack([])
    return out
''',
    cpp='''
void arrange(const vector<int>& nums, vector<bool>& used, vector<int>& path, vector<vector<int>>& out) {
    if (path.size() == nums.size()) {
        out.push_back(path);
        return;
    }
    for (size_t i = 0; i < nums.size(); i++) {
        if (used[i]) continue;
        used[i] = true;
        path.push_back(nums[i]);
        arrange(nums, used, path, out);
        path.pop_back();
        used[i] = false;
    }
}

vector<vector<int>> permute(const vector<int>& nums) {
    vector<vector<int>> out;
    vector<bool> used(nums.size(), false);
    vector<int> path;
    arrange(nums, used, path, out);
    return out;
}
''',
    pyd="print(_out(_sorted(permute(_ints(0)))))",
    cppd='cout << _out(_sorted(permute(_ints(0)))) << "\\n";',
    tests=["1 2 3", "0 1", "1"],
    hidden=["3 -1 2", "4 1 3 2", "5 9"])

add(id="subsets", title="Subsets", skill="Backtracking", d=2,
    brief="List every subset of some numbers.",
    prompt="The numbers are all different. Return every subset (the power set), including the empty set, in any order.\nInput: the numbers. The driver sorts each subset and the list; the empty set prints as '-'.",
    ask=["Does the empty set count as a subset?", "Are all the numbers different?",
         "Should the subsets be sorted by size?", "Can I use a bitmask instead of recursion?"],
    why="The driver sorts the output, and bitmask vs recursion is your choice. The empty set changes the count, and duplicates would create repeated subsets.",
    cx="O(n²)|O(2ⁿ)|*O(n·2ⁿ)|O(n!)",
    expl="Each number is in or out, giving 2ⁿ subsets, and copying each one costs up to n: O(n·2ⁿ).",
    hint="For each number, branch twice: once taking it, once skipping it.",
    steps="backtrack(i, path):\nIf i == n, save a copy of path.\nOtherwise: add nums[i], recurse with i + 1, remove it, then recurse with i + 1 without it.",
    py='''
def subsets(nums):
    out = []

    def backtrack(i, path):
        if i == len(nums):
            out.append(path[:])
            return
        path.append(nums[i])
        backtrack(i + 1, path)
        path.pop()
        backtrack(i + 1, path)

    backtrack(0, [])
    return out
''',
    cpp='''
void pick(const vector<int>& nums, size_t i, vector<int>& path, vector<vector<int>>& out) {
    if (i == nums.size()) {
        out.push_back(path);
        return;
    }
    path.push_back(nums[i]);
    pick(nums, i + 1, path, out);
    path.pop_back();
    pick(nums, i + 1, path, out);
}

vector<vector<int>> subsets(const vector<int>& nums) {
    vector<vector<int>> out;
    vector<int> path;
    pick(nums, 0, path, out);
    return out;
}
''',
    pyd="print(_out(_sortall(subsets(_ints(0)))))",
    cppd='cout << _out(_sortall(subsets(_ints(0)))) << "\\n";',
    tests=["1 2 3", "0", "5 1"],
    hidden=["4 1 3 2", "-1 7"])

add(id="subsets-ii", title="Subsets II", skill="Backtracking", d=2,
    brief="List every subset of some numbers that may contain repeats.",
    prompt="The numbers may contain duplicates. Return every subset, including the empty set, with no subset appearing twice. Any order is fine.\nInput: the numbers. The driver sorts each subset and the list; the empty set prints as '-'.",
    ask=["Do [1, 2] from the first 2 and [1, 2] from the second 2 count as one subset?", "Does the empty set count?",
         "Can the numbers be negative?", "Should I return how many subsets there are?"],
    why="Negative numbers change nothing, and the list itself is asked for. Treating equal values as one subset is the heart of the problem, and the empty set changes the output.",
    cx="O(n²)|O(2ⁿ)|*O(n·2ⁿ)|O(n!)",
    expl="At most 2ⁿ subsets, each copied in O(n), plus O(n log n) to sort first: O(n·2ⁿ).",
    hint="Sort first. When you skip a number, skip all its copies too.",
    steps="Sort nums.\nbacktrack(start, path): save a copy of path.\nFor i from start: if i > start and nums[i] == nums[i−1], skip.\nAdd nums[i], recurse with i + 1, remove it.",
    py='''
def subsets_with_dup(nums):
    nums.sort()
    out = []

    def backtrack(start, path):
        out.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return out
''',
    cpp='''
void collect(const vector<int>& nums, size_t start, vector<int>& path, vector<vector<int>>& out) {
    out.push_back(path);
    for (size_t i = start; i < nums.size(); i++) {
        if (i > start && nums[i] == nums[i - 1]) continue;
        path.push_back(nums[i]);
        collect(nums, i + 1, path, out);
        path.pop_back();
    }
}

vector<vector<int>> subsetsWithDup(vector<int> nums) {
    sort(nums.begin(), nums.end());
    vector<vector<int>> out;
    vector<int> path;
    collect(nums, 0, path, out);
    return out;
}
''',
    pyd="print(_out(_sortall(subsets_with_dup(_ints(0)))))",
    cppd='cout << _out(_sortall(subsetsWithDup(_ints(0)))) << "\\n";',
    tests=["1 2 2", "0", "4 4 4"],
    hidden=["2 1 2 1", "3 1 2", "5 5"])

add(id="word-search", title="Word Search", skill="Backtracking", d=2,
    brief="Check whether a word can be traced through a grid of letters.",
    prompt="Return true if the word can be traced through the grid by moving up, down, left or right, without using the same cell twice.\nInput: line 1 the word, then one grid row per line, like ABCE.",
    ask=["Can the path move diagonally?", "Can one cell be used twice in the same word?",
         "Is the grid always square?", "Should I return where the word starts?"],
    why="The grid's shape doesn't matter, and only true/false is asked. Diagonal moves and reusing cells both change which words can be found.",
    cx="O(m·n)|O(m·n·L)|*O(m·n·3ᴸ)|O((m·n)!)",
    expl="From each of the m·n starting cells, the search branches at most 3 ways per letter (it never goes back the way it came): O(m·n·3ᴸ) for a word of length L.",
    hint="Try every starting cell. Mark a cell while it's on the current path, and unmark it when you back out.",
    steps="dfs(r, c, i): if i == len(word), return true.\nIf (r, c) is outside the grid or grid[r][c] != word[i], return false.\nMark the cell, try the four neighbours with i + 1, then unmark it.\nReturn true if dfs(r, c, 0) succeeds from any cell.",
    py='''
def exist(board, word):
    rows, cols = len(board), len(board[0])

    def dfs(r, c, i):
        if i == len(word):
            return True
        if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i]:
            return False
        board[r][c] = '#'
        found = (dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or
                 dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1))
        board[r][c] = word[i]
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))
''',
    cpp='''
bool trace(vector<vector<char>>& b, const string& word, int r, int c, size_t i) {
    if (i == word.size()) return true;
    if (r < 0 || c < 0 || r >= (int)b.size() || c >= (int)b[0].size() || b[r][c] != word[i]) return false;
    b[r][c] = '#';
    bool found = trace(b, word, r + 1, c, i + 1) || trace(b, word, r - 1, c, i + 1) ||
                 trace(b, word, r, c + 1, i + 1) || trace(b, word, r, c - 1, i + 1);
    b[r][c] = word[i];
    return found;
}

bool exist(vector<vector<char>>& board, const string& word) {
    for (int r = 0; r < (int)board.size(); r++)
        for (int c = 0; c < (int)board[0].size(); c++)
            if (trace(board, word, r, c, 0)) return true;
    return false;
}
''',
    pyd="print(_out(exist(_cgrid(1), _line(0).strip())))",
    cppd='auto board = _cgrid(1);\ncout << _out(exist(board, _words(0)[0])) << "\\n";',
    tests=["ABCCED\nABCE\nSFCS\nADEE", "SEE\nABCE\nSFCS\nADEE", "ABCB\nABCE\nSFCS\nADEE"],
    hidden=["A\nA", "AB\nA", "AAAA\nAA\nAA", "ACE\nAB\nCD", "AAB\nCAA\nAAA\nBCD"])

add(id="palindrome-partitioning", title="Palindrome Partitioning", skill="Backtracking", d=2,
    brief="Split a string into pieces that are all palindromes, in every possible way.",
    prompt="Return every way to split s into pieces where each piece is a palindrome (reads the same forwards and backwards). Keep the pieces in their original order. Any order of the splits is fine.\nInput: the string. The driver sorts the list of splits; each split prints on its own line.",
    ask=["Does a single letter count as a palindrome?", "Must the pieces stay in their original order?",
         "Is s always lowercase?", "Should I return only the split with the fewest pieces?"],
    why="Letter case makes no difference here, and every split is asked for, not just the shortest. Single letters guarantee at least one answer, and the order rule means you only choose where to cut.",
    cx="O(n²)|O(2ⁿ)|*O(n·2ⁿ)|O(n!)",
    expl="There are n − 1 gaps where you could cut, so up to 2ⁿ⁻¹ splits, each checked and copied in O(n): O(n·2ⁿ).",
    hint="Choose the first piece: try every prefix that is a palindrome, then split the rest the same way.",
    steps="backtrack(start, path): if start == len(s), save a copy.\nFor end from start + 1 to len(s): if s[start:end] is a palindrome, add it, recurse from end, then remove it.",
    py='''
def partition(s):
    out = []

    def backtrack(start, path):
        if start == len(s):
            out.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if piece == piece[::-1]:
                path.append(piece)
                backtrack(end, path)
                path.pop()

    backtrack(0, [])
    return out
''',
    cpp='''
void cut(const string& s, size_t start, vector<string>& path, vector<vector<string>>& out) {
    if (start == s.size()) {
        out.push_back(path);
        return;
    }
    for (size_t end = start + 1; end <= s.size(); end++) {
        string piece = s.substr(start, end - start);
        if (string(piece.rbegin(), piece.rend()) != piece) continue;
        path.push_back(piece);
        cut(s, end, path, out);
        path.pop_back();
    }
}

vector<vector<string>> partition(const string& s) {
    vector<vector<string>> out;
    vector<string> path;
    cut(s, 0, path, out);
    return out;
}
''',
    pyd="print(_out(_sorted(partition(_line(0).strip()))))",
    cppd='cout << _out(_sorted(partition(_words(0)[0]))) << "\\n";',
    tests=["aab", "a", "racecar"],
    hidden=["abba", "abc", "aaaa"])

add(id="n-queens", title="N-Queens", skill="Backtracking", d=3,
    brief="Place queens on a chessboard so that none can attack another.",
    prompt="Place n queens on an n × n board so that no two share a row, column or diagonal. Return every solution as a list of n strings, with 'Q' for a queen and '.' for an empty square. Any order is fine.\nInput: n. The driver sorts the solutions and prints each one on a line.",
    ask=["Do queens attack along diagonals as well as rows and columns?", "Should I return every board, or just how many there are?",
         "Is the board always 8 × 8?", "Can two solutions be rotations of each other?"],
    why="n is given, so it isn't always 8, and rotated boards simply count as separate solutions. The attack rules decide which squares are safe, and the output format is boards, not a count.",
    cx="O(n²)|O(2ⁿ)|*O(n!)|O(nⁿ)",
    expl="One queen per row: the first row has n choices, the next at most n − 1, and so on, so the search is bounded by O(n!).",
    hint="Put exactly one queen in each row. Track which columns and diagonals are already taken.",
    steps="Use sets for columns, (row − col) and (row + col).\nplace(row): if row == n, save the board.\nFor each col: if it's free in all three sets, put a queen there, add it to the sets, place(row + 1), then remove it.",
    py='''
def solve_n_queens(n):
    out = []
    cols, diag, anti = set(), set(), set()
    board = [['.'] * n for _ in range(n)]

    def place(r):
        if r == n:
            out.append([''.join(row) for row in board])
            return
        for c in range(n):
            if c in cols or r - c in diag or r + c in anti:
                continue
            cols.add(c); diag.add(r - c); anti.add(r + c)
            board[r][c] = 'Q'
            place(r + 1)
            board[r][c] = '.'
            cols.remove(c); diag.remove(r - c); anti.remove(r + c)

    place(0)
    return out
''',
    cpp='''
void place(int n, int r, vector<string>& board, vector<bool>& cols, vector<bool>& diag,
           vector<bool>& anti, vector<vector<string>>& out) {
    if (r == n) {
        out.push_back(board);
        return;
    }
    for (int c = 0; c < n; c++) {
        if (cols[c] || diag[r - c + n] || anti[r + c]) continue;
        cols[c] = diag[r - c + n] = anti[r + c] = true;
        board[r][c] = 'Q';
        place(n, r + 1, board, cols, diag, anti, out);
        board[r][c] = '.';
        cols[c] = diag[r - c + n] = anti[r + c] = false;
    }
}

vector<vector<string>> solveNQueens(int n) {
    vector<vector<string>> out;
    vector<string> board(n, string(n, '.'));
    vector<bool> cols(n, false), diag(2 * n, false), anti(2 * n, false);
    place(n, 0, board, cols, diag, anti, out);
    return out;
}
''',
    pyd="print(_out(_sorted(solve_n_queens(_int(0)))))",
    cppd='cout << _out(_sorted(solveNQueens(_int(0)))) << "\\n";',
    tests=["4", "1", "3"],
    hidden=["2", "5", "6"])

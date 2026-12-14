"""Sliding window, stacks, binary search."""
from algo_lib import add

add(id="permutation-in-string", title="Permutation in String", skill="Sliding window", d=2,
    brief="Check whether one word's letters appear, scrambled, inside another string.",
    prompt="Return true if some contiguous piece of s2 is a rearrangement of s1: the same letters with the same counts. Both use lowercase letters only.\nInput: line 1 s1, line 2 s2.",
    ask=["Does the matching piece have to be contiguous in s2?", "Do the letter counts have to match exactly?",
         "Can I use a dictionary for the counts?", "Should I return where the match starts?"],
    why="Counting with a dictionary is your call, and 'check whether' already means true/false. Contiguity and exact counts define what a match is.",
    cx="O(1)|*O(n)|O(n log n)|O(n²)",
    expl="Slide a window as long as s1 across s2, adding the letter that enters and removing the one that leaves. Comparing two 26-letter counts is constant work, so O(n).",
    hint="Use a window exactly as long as s1, and keep letter counts for s1 and for the window.",
    steps="Count s1's letters.\nCount the first len(s1) letters of s2.\nSlide right one letter at a time: add the new letter, remove the one that left.\nIf the counts ever match, return true.",
    py='''
def check_inclusion(s1, s2):
    k = len(s1)
    if k > len(s2):
        return False
    need = [0] * 26
    have = [0] * 26
    for i in range(k):
        need[ord(s1[i]) - 97] += 1
        have[ord(s2[i]) - 97] += 1
    if need == have:
        return True
    for i in range(k, len(s2)):
        have[ord(s2[i]) - 97] += 1
        have[ord(s2[i - k]) - 97] -= 1
        if need == have:
            return True
    return False
''',
    cpp='''
bool checkInclusion(const string& s1, const string& s2) {
    int k = (int)s1.size();
    if (k > (int)s2.size()) return false;
    array<int, 26> need{}, have{};
    for (int i = 0; i < k; i++) {
        need[s1[i] - 'a']++;
        have[s2[i] - 'a']++;
    }
    if (need == have) return true;
    for (int i = k; i < (int)s2.size(); i++) {
        have[s2[i] - 'a']++;
        have[s2[i - k] - 'a']--;
        if (need == have) return true;
    }
    return false;
}
''',
    pyd="print(_out(check_inclusion(_line(0).strip(), _line(1).strip())))",
    cppd='string a = _line(0), b = _line(1);\ncout << _out(checkInclusion(a, b)) << "\\n";',
    tests=["ab\neidbaooo", "ab\neidboaoo", "adc\ndcda"],
    hidden=["abc\nab", "a\na", "hello\nooolleoooleh", "xyz\nafdgzyxksldfm"])

add(id="min-window", title="Minimum Window Substring", skill="Sliding window", d=3,
    brief="Find the shortest piece of a string that contains all the letters of another.",
    prompt="Return the shortest contiguous piece of s containing every character of t, repeats included (t = \"aab\" needs two a's). Upper and lower case are different. If there's no such piece, return an empty string (shown as empty). The answer is unique.\nInput: line 1 s, line 2 t.",
    ask=["If t repeats a letter, does the window need that many copies?", "Are uppercase and lowercase different letters?",
         "Can I use two pointers?", "Is t always shorter than s?"],
    why="Two pointers is your approach to choose, and a longer t simply has no answer. Repeats and case decide what 'contains' means.",
    cx="O(log n)|*O(n + m)|O(n·m)|O(n²·m)",
    expl="Grow the right edge until the window covers t, then shrink the left edge while it still does, recording the shortest. Each edge moves at most n times: O(n + m).",
    hint="Expand the right edge until the window has everything, then shrink the left edge as far as you can.",
    steps="Count what t needs; missing = len(t).\nMove right across s: if that letter was still needed, missing −= 1.\nWhile missing == 0: record the window if it's the shortest, then drop the left letter (if it's needed again, missing += 1) and move left.\nReturn the shortest window.",
    py='''
def min_window(s, t):
    need = Counter(t)
    missing = len(t)
    left = 0
    best_len, best_start = float('inf'), 0
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if right - left + 1 < best_len:
                best_len, best_start = right - left + 1, left
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return '' if best_len == float('inf') else s[best_start:best_start + best_len]
''',
    cpp='''
string minWindow(const string& s, const string& t) {
    unordered_map<char, int> need;
    for (char c : t) need[c]++;
    int missing = (int)t.size(), left = 0, bestLen = INT_MAX, bestStart = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        if (need[s[right]] > 0) missing--;
        need[s[right]]--;
        while (missing == 0) {
            if (right - left + 1 < bestLen) {
                bestLen = right - left + 1;
                bestStart = left;
            }
            need[s[left]]++;
            if (need[s[left]] > 0) missing++;
            left++;
        }
    }
    return bestLen == INT_MAX ? "" : s.substr(bestStart, bestLen);
}
''',
    pyd="r = min_window(_line(0).strip(), _line(1).strip())\nprint(r if r else 'empty')",
    cppd='string s = _line(0), t = _line(1);\nstring r = minWindow(s, t);\ncout << (r.empty() ? "empty" : r) << "\\n";',
    tests=["ADOBECODEBANC\nABC", "a\na", "a\naa"],
    hidden=["ab\nb", "aaflslflsldkalskaaa\naaa", "cabwefgewcwaefgcf\ncae", "bba\nab"])

add(id="daily-temperatures", title="Daily Temperatures", skill="Stack", d=2,
    brief="For each day, find how long until it gets warmer.",
    prompt="temps[i] is the temperature on day i. For each day, return how many days you must wait for a strictly warmer day, or 0 if none comes.\nInput: a list of temperatures.",
    ask=["Does 'warmer' mean strictly warmer, or does equal count?", "What should a day get if it never gets warmer?",
         "Can I use a stack?", "Are the temperatures in Fahrenheit or Celsius?"],
    why="A stack is your tool to pick, and units don't matter when comparing. Strict vs equal changes which day counts, and the never-warmer case changes the output.",
    cx="O(1)|*O(n)|O(n log n)|O(n²)",
    expl="Keep a stack of days still waiting for a warmer day. Each new day pops every colder day and answers it. Every day is pushed and popped at most once: O(n).",
    hint="Keep a stack of days that haven't found a warmer day yet.",
    steps="answer = all zeros; stack = empty.\nFor each day i: while the day on top of the stack is colder than today, pop it (j) and set answer[j] = i − j.\nPush i.\nReturn answer.",
    py='''
def daily_temperatures(temps):
    ans = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            ans[j] = i - j
        stack.append(i)
    return ans
''',
    cpp='''
vector<int> dailyTemperatures(const vector<int>& temps) {
    vector<int> ans(temps.size(), 0);
    vector<int> st;
    for (int i = 0; i < (int)temps.size(); i++) {
        while (!st.empty() && temps[st.back()] < temps[i]) {
            int j = st.back();
            st.pop_back();
            ans[j] = i - j;
        }
        st.push_back(i);
    }
    return ans;
}
''',
    pyd="print(_out(daily_temperatures(_ints(0))))",
    cppd='auto temps = _ints(0);\ncout << _out(dailyTemperatures(temps)) << "\\n";',
    tests=["73 74 75 71 69 72 76 73", "30 40 50 60", "30 60 90"],
    hidden=["50", "90 80 70", "70 70 71", "55 38 53 81 61 93 97 32 43 78"])

add(id="eval-rpn", title="Evaluate Reverse Polish Notation", skill="Stack", d=2,
    brief="Work out the value of a maths expression written in reverse Polish notation.",
    prompt="tokens is an expression in reverse Polish notation: operators come after their two operands, so \"2 1 + 3 *\" means (2 + 1) × 3 = 9. Operators are + - * /. Division truncates toward zero (−7 / 2 = −3). The expression is always valid. Return its value.\nInput: tokens separated by spaces.",
    ask=["How should division round, especially with negative numbers?", "Which operators can appear?",
         "Can I use a stack?", "Should I print each step?"],
    why="A stack is your pick, and printing steps breaks the output. The rounding rule changes answers with negatives, and the operator list decides what you handle.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Push numbers on a stack. For an operator, pop two numbers, apply it and push the result. One pass: O(n).",
    hint="Numbers go on a stack; an operator uses the top two. In Python, // rounds down, so use int(a / b) for truncation.",
    steps="For each token: if it's a number, push it.\nOtherwise pop b, then pop a, compute a op b and push it.\nReturn the one number left.",
    py='''
def eval_rpn(tokens):
    stack = []
    for tok in tokens:
        if tok in ('+', '-', '*', '/'):
            b = stack.pop()
            a = stack.pop()
            if tok == '+':
                stack.append(a + b)
            elif tok == '-':
                stack.append(a - b)
            elif tok == '*':
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(tok))
    return stack[0]
''',
    cpp='''
int evalRPN(const vector<string>& tokens) {
    vector<int> st;
    for (const string& tok : tokens) {
        if (tok == "+" || tok == "-" || tok == "*" || tok == "/") {
            int b = st.back(); st.pop_back();
            int a = st.back(); st.pop_back();
            if (tok == "+") st.push_back(a + b);
            else if (tok == "-") st.push_back(a - b);
            else if (tok == "*") st.push_back(a * b);
            else st.push_back(a / b);
        } else {
            st.push_back(stoi(tok));
        }
    }
    return st.back();
}
''',
    pyd="print(_out(eval_rpn(_words(0))))",
    cppd='auto tokens = _words(0);\ncout << _out(evalRPN(tokens)) << "\\n";',
    tests=["2 1 + 3 *", "4 13 5 / +", "10 6 9 3 + -11 * / * 17 + 5 +"],
    hidden=["7 -2 /", "-7 2 /", "3", "15 7 1 1 + - / 3 * 2 1 1 + + -"])

add(id="largest-rectangle", title="Largest Rectangle in Histogram", skill="Stack", d=3,
    brief="Find the biggest rectangle in a bar chart.",
    prompt="heights[i] is a bar of width 1. Return the area of the largest rectangle that fits inside the bars: it can span several neighbouring bars and is as tall as the shortest of them.\nInput: a list of non-negative heights.",
    ask=["Does the rectangle have to stay within neighbouring bars?", "Are all the bars 1 wide?",
         "Can I use a stack?", "Should I return where the rectangle is?"],
    why="The stack is your tool, and the brief asks for the biggest rectangle's size, not its position. Neighbouring bars and bar width define which rectangles exist.",
    cx="O(log n)|*O(n)|O(n log n)|O(n²)",
    expl="Keep a stack of bars with rising heights. When a shorter bar arrives, pop the taller ones: each popped bar's rectangle ends here and starts just after the bar below it on the stack. Each bar is pushed and popped once: O(n).",
    hint="For each bar, find how far it can stretch left and right before hitting a shorter bar. A rising stack finds this for every bar at once.",
    steps="Add a 0-height bar at the end.\nFor each i: while the bar on top of the stack is taller than heights[i], pop it; width = i if the stack is now empty, else i − top − 1; update best with height × width.\nPush i.\nReturn best.",
    py='''
def largest_rectangle(heights):
    hs = heights + [0]
    stack = []
    best = 0
    for i, h in enumerate(hs):
        while stack and hs[stack[-1]] > h:
            top = hs[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            best = max(best, top * width)
        stack.append(i)
    return best
''',
    cpp='''
int largestRectangle(vector<int> hs) {
    hs.push_back(0);
    vector<int> st;
    int best = 0;
    for (int i = 0; i < (int)hs.size(); i++) {
        while (!st.empty() && hs[st.back()] > hs[i]) {
            int top = hs[st.back()];
            st.pop_back();
            int width = st.empty() ? i : i - st.back() - 1;
            best = max(best, top * width);
        }
        st.push_back(i);
    }
    return best;
}
''',
    pyd="print(_out(largest_rectangle(_ints(0))))",
    cppd='auto heights = _ints(0);\ncout << _out(largestRectangle(heights)) << "\\n";',
    tests=["2 1 5 6 2 3", "2 4", "1 1 1 1"],
    hidden=["0", "6 2 5 4 5 1 6", "5 4 3 2 1", "2 1 2"])

add(id="min-stack", title="Min Stack", skill="Stack", d=2,
    brief="Build a stack that can also tell you its smallest value instantly.",
    prompt="Implement MinStack with push(x), pop(), top() and get_min() (getMin in C++). Every operation must be O(1). pop, top and get_min are only called when the stack isn't empty.\nInput: one operation per line, like \"push 5\" or \"getMin\". The driver prints what top and getMin return.",
    ask=["Will pop, top or getMin ever be called on an empty stack?", "Does getMin have to be O(1), or can it scan?",
         "Can I use a Python list as the stack?", "Should push return anything?"],
    why="Using a list is your choice, and push returns nothing. Empty calls decide what you guard against, and the O(1) rule is what forces a second stack.",
    cx="*O(1)|O(log n)|O(n)|O(n log n)",
    expl="Keep a second stack holding the minimum so far at each level. push adds min(x, current min); pop removes from both. Every operation is O(1).",
    hint="Next to each value, remember what the minimum was when it was pushed.",
    steps="Keep two stacks: vals and mins.\npush(x): add x to vals and min(x, top of mins) to mins.\npop(): pop both.\ntop(): top of vals. get_min(): top of mins.",
    py='''
class MinStack:
    def __init__(self):
        self.vals = []
        self.mins = []

    def push(self, x):
        self.vals.append(x)
        self.mins.append(x if not self.mins else min(x, self.mins[-1]))

    def pop(self):
        self.vals.pop()
        self.mins.pop()

    def top(self):
        return self.vals[-1]

    def get_min(self):
        return self.mins[-1]
''',
    cpp='''
class MinStack {
public:
    void push(int x) {
        vals.push_back(x);
        mins.push_back(mins.empty() ? x : min(x, mins.back()));
    }
    void pop() {
        vals.pop_back();
        mins.pop_back();
    }
    int top() { return vals.back(); }
    int getMin() { return mins.back(); }

private:
    vector<int> vals, mins;
};
''',
    cpp_starter_code='''class MinStack {
public:
    void push(int x) {
        // your code here
    }
    void pop() {
        // your code here
    }
    int top() {
        // your code here
        return 0;
    }
    int getMin() {
        // your code here
        return 0;
    }
};
''',
    pyd='''
s = MinStack()
out = []
for i in range(len(_LINES)):
    w = _words(i)
    if not w:
        continue
    if w[0] == 'push':
        s.push(int(w[1]))
    elif w[0] == 'pop':
        s.pop()
    elif w[0] == 'top':
        out.append(str(s.top()))
    else:
        out.append(str(s.get_min()))
print('\\n'.join(out))
''',
    cppd='''MinStack s;
for (size_t i = 0; i < _lines().size(); i++) {
    auto w = _words(i);
    if (w.empty()) continue;
    if (w[0] == "push") s.push(stoi(w[1]));
    else if (w[0] == "pop") s.pop();
    else if (w[0] == "top") cout << s.top() << "\\n";
    else cout << s.getMin() << "\\n";
}''',
    tests=["push -2\npush 0\npush -3\ngetMin\npop\ntop\ngetMin", "push 5\ntop\ngetMin", "push 2\npush 1\npush 1\npop\ngetMin"],
    hidden=["push 3\npush 5\ngetMin\npush 2\npush 1\ngetMin\npop\ngetMin\npop\ngetMin\ntop",
            "push 1\npush 2\npush 3\ngetMin\npop\npop\ngetMin\ntop", "push 0\npush 1\npush 0\ngetMin\npop\ngetMin"])

add(id="wildcard-parens", title="Valid Parenthesis String", skill="Greedy", d=2,
    brief="Check whether brackets can be balanced when some characters are wildcards.",
    prompt="s holds '(', ')' and '*'. Each '*' can act as '(', as ')', or as nothing. Return true if some choice makes s a valid bracket string, where every '(' is closed by a later ')'. An empty string is valid.\nInput: one line (possibly empty).",
    ask=["What can a '*' stand for?", "Is an empty string valid?",
         "Should I try every combination of the stars?", "Can I use recursion?"],
    why="Trying every combination or recursing is a strategy you pick, and too slow here. What '*' may stand for and whether empty is valid set the rules.",
    cx="O(1)|O(log n)|*O(n)|O(3ⁿ)",
    expl="Track the fewest and the most open brackets you could have. '(' raises both, ')' lowers both, '*' lowers the low and raises the high. If the high goes below 0 it's hopeless; keep the low at 0 or more. Valid if the low ends at 0. One pass: O(n).",
    hint="You don't have to choose for each star. Track the smallest and largest number of open brackets you could have.",
    steps="lo = hi = 0.\nFor each char: '(' → lo++, hi++; ')' → lo--, hi--; '*' → lo--, hi++.\nIf hi < 0 return false. lo = max(lo, 0).\nReturn lo == 0.",
    py='''
def check_valid_string(s):
    lo = hi = 0
    for ch in s:
        if ch == '(':
            lo += 1
            hi += 1
        elif ch == ')':
            lo -= 1
            hi -= 1
        else:
            lo -= 1
            hi += 1
        if hi < 0:
            return False
        lo = max(lo, 0)
    return lo == 0
''',
    cpp='''
bool checkValidString(const string& s) {
    int lo = 0, hi = 0;
    for (char ch : s) {
        if (ch == '(') { lo++; hi++; }
        else if (ch == ')') { lo--; hi--; }
        else { lo--; hi++; }
        if (hi < 0) return false;
        lo = max(lo, 0);
    }
    return lo == 0;
}
''',
    pyd="print(_out(check_valid_string(_line(0).strip())))",
    cppd='string s = _line(0);\ncout << _out(checkValidString(s)) << "\\n";',
    tests=["()", "(*)", "(*))"],
    hidden=["", "((*", ")(", "(((******))", "*)("])

add(id="search-rotated", title="Search in Rotated Sorted Array", skill="Binary search", d=2,
    brief="Find a number in a sorted list that has been rotated.",
    prompt="A sorted list of distinct numbers was rotated at an unknown point (like 4 5 6 7 0 1 2). Return the index of target, or -1 if it isn't there, in O(log n).\nInput: line 1 the list, line 2 the target.",
    ask=["Are all the numbers distinct?", "Do you need O(log n), or is a simple scan fine?",
         "Can I un-rotate the list first?", "Will the target always be a whole number?"],
    why="Un-rotating first is an approach (and O(n)), and the target is always a whole number. Distinct values let you tell which half is sorted, and the time limit rules out scanning.",
    cx="O(1)|*O(log n)|O(n)|O(n log n)",
    expl="Binary search where, at every step, one half is in sorted order. If the target lies in that half's range, search it; otherwise search the other half. O(log n).",
    hint="After picking mid, one of the two halves is always sorted. Check whether the target falls inside that half.",
    steps="lo = 0, hi = last.\nWhile lo <= hi: if nums[mid] == target, return mid.\nIf nums[lo] <= nums[mid] (left half sorted): go left if nums[lo] <= target < nums[mid], else go right.\nOtherwise (right half sorted): go right if nums[mid] < target <= nums[hi], else go left.\nReturn -1.",
    py='''
def search_rotated(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
''',
    cpp='''
int searchRotated(const vector<int>& nums, int target) {
    int lo = 0, hi = (int)nums.size() - 1;
    while (lo <= hi) {
        int mid = (lo + hi) / 2;
        if (nums[mid] == target) return mid;
        if (nums[lo] <= nums[mid]) {
            if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
            else lo = mid + 1;
        } else {
            if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
            else hi = mid - 1;
        }
    }
    return -1;
}
''',
    pyd="print(_out(search_rotated(_ints(0), _int(1))))",
    cppd='auto nums = _ints(0);\nint target = _int(1);\ncout << _out(searchRotated(nums, target)) << "\\n";',
    tests=["4 5 6 7 0 1 2\n0", "4 5 6 7 0 1 2\n3", "1\n0"],
    hidden=["1\n1", "3 1\n1", "5 1 3\n5", "6 7 8 1 2 3 4 5\n8", "1 2 3 4 5\n4"])

add(id="find-min-rotated", title="Find Minimum in Rotated Sorted Array", skill="Binary search", d=2,
    brief="Find the smallest number in a sorted list that has been rotated.",
    prompt="A sorted list of distinct numbers was rotated somewhere (or not at all). Return its smallest number in O(log n).\nInput: a non-empty list.",
    ask=["Are all the numbers distinct?", "Do you need something faster than checking every number?",
         "Should I return the smallest value or where it is?", "Will the list fit in memory?"],
    why="The brief already asks for the smallest number, and the list is handed to you. Distinct values make the halves comparable, and the speed requirement rules out scanning.",
    cx="O(1)|*O(log n)|O(n)|O(n log n)",
    expl="Compare mid with the last element. If nums[mid] > nums[hi], the drop (and the minimum) is to the right; otherwise it's at mid or to its left. Halving each time: O(log n).",
    hint="Compare nums[mid] with nums[hi]. Which side must the minimum be on?",
    steps="lo = 0, hi = last.\nWhile lo < hi: mid = (lo + hi) // 2.\nIf nums[mid] > nums[hi]: lo = mid + 1, else hi = mid.\nReturn nums[lo].",
    py='''
def find_min(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]
''',
    cpp='''
int findMin(const vector<int>& nums) {
    int lo = 0, hi = (int)nums.size() - 1;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (nums[mid] > nums[hi]) lo = mid + 1;
        else hi = mid;
    }
    return nums[lo];
}
''',
    pyd="print(_out(find_min(_ints(0))))",
    cppd='auto nums = _ints(0);\ncout << _out(findMin(nums)) << "\\n";',
    tests=["3 4 5 1 2", "4 5 6 7 0 1 2", "11 13 15 17"],
    hidden=["2 1", "5", "2 3 4 5 1", "10 1 2 3 4 5 6"])

add(id="search-matrix", title="Search a 2D Matrix", skill="Binary search", d=2,
    brief="Find a number in a sorted grid.",
    prompt="Each row of the grid is sorted left to right, and each row starts with a number bigger than the previous row's last. Return true if target is in the grid, in O(log(m·n)).\nInput: line 1 the target, then one grid row per line.",
    ask=["Does each row start higher than the previous row ends?", "How fast does it need to be?",
         "Can the grid hold negative numbers?", "Should I return the row and column?"],
    why="Negative numbers don't change the search, and the brief asks whether it's there, not where. The row-to-row rule means the grid reads as one sorted list, and the speed target says binary search.",
    cx="O(1)|*O(log(m·n))|O(m + n)|O(m·n)",
    expl="Treat the grid as one sorted list of m·n numbers: index k is row k // n, column k % n. Binary search it: O(log(m·n)).",
    hint="Pretend the rows are glued end to end into one sorted list.",
    steps="lo = 0, hi = m·n − 1.\nWhile lo <= hi: mid; value = grid[mid // n][mid % n].\nIf it equals target return true; otherwise move lo or hi as in normal binary search.\nReturn false.",
    py='''
def search_matrix(grid, target):
    m, n = len(grid), len(grid[0])
    lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        v = grid[mid // n][mid % n]
        if v == target:
            return True
        if v < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
''',
    cpp='''
bool searchMatrix(const vector<vector<int>>& grid, int target) {
    int m = (int)grid.size(), n = (int)grid[0].size();
    int lo = 0, hi = m * n - 1;
    while (lo <= hi) {
        int mid = (lo + hi) / 2;
        int v = grid[mid / n][mid % n];
        if (v == target) return true;
        if (v < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return false;
}
''',
    pyd="print(_out(search_matrix(_grid(1), _int(0))))",
    cppd='auto grid = _grid(1);\nint target = _int(0);\ncout << _out(searchMatrix(grid, target)) << "\\n";',
    tests=["3\n1 3 5 7\n10 11 16 20\n23 30 34 60", "13\n1 3 5 7\n10 11 16 20\n23 30 34 60", "5\n5"],
    hidden=["2\n1", "60\n1 3 5 7\n10 11 16 20\n23 30 34 60", "-4\n-10 -5 -4\n0 2 9", "8\n1 3\n5 7"])

add(id="median-two-sorted", title="Median of Two Sorted Arrays", skill="Binary search", d=3,
    brief="Find the median of two sorted lists put together.",
    prompt="nums1 and nums2 are each sorted ascending; either may be empty, but not both. Return the median of all their numbers together. It must run in O(log(m + n)), so you can't merge them.\nInput: line 1 nums1, line 2 nums2. Output: 5 decimal places.",
    ask=["Can one of the lists be empty?", "Is merging fast enough, or do you need O(log(m + n))?",
         "Will the numbers fit in a normal int?", "Should I print the merged list too?"],
    why="The numbers are ordinary ints, and printing extra breaks the output. An empty list is the edge case that breaks most attempts, and the time limit is what rules out merging.",
    cx="O(1)|*O(log(min(m, n)))|O(m + n)|O((m + n) log(m + n))",
    expl="Binary search a cut in the shorter list; the cut in the longer list follows so the two left parts hold half the numbers. The cut is right when both left maxima are ≤ both right minima. O(log(min(m, n))).",
    hint="Choose how many numbers from the shorter list go in the 'left half'; the rest of the left half comes from the other list. Binary search that count.",
    steps="Make A the shorter list. half = (m + n + 1) // 2.\nBinary search i from 0 to m; j = half − i.\nCompare A[i−1], A[i], B[j−1], B[j] (±infinity past the ends).\nIf A[i−1] > B[j], move left; if B[j−1] > A[i], move right.\nOtherwise: odd total → max of the lefts; even → (max of lefts + min of rights) / 2.",
    py='''
def find_median(a, b):
    if len(a) > len(b):
        a, b = b, a
    m, n = len(a), len(b)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = half - i
        a_left = a[i - 1] if i > 0 else float('-inf')
        a_right = a[i] if i < m else float('inf')
        b_left = b[j - 1] if j > 0 else float('-inf')
        b_right = b[j] if j < n else float('inf')
        if a_left > b_right:
            hi = i - 1
        elif b_left > a_right:
            lo = i + 1
        elif (m + n) % 2:
            return float(max(a_left, b_left))
        else:
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
    return 0.0
''',
    cpp='''
double findMedian(vector<int> a, vector<int> b) {
    if (a.size() > b.size()) swap(a, b);
    int m = (int)a.size(), n = (int)b.size();
    int half = (m + n + 1) / 2, lo = 0, hi = m;
    while (lo <= hi) {
        int i = (lo + hi) / 2, j = half - i;
        double aLeft = i > 0 ? a[i - 1] : -INFINITY;
        double aRight = i < m ? a[i] : INFINITY;
        double bLeft = j > 0 ? b[j - 1] : -INFINITY;
        double bRight = j < n ? b[j] : INFINITY;
        if (aLeft > bRight) hi = i - 1;
        else if (bLeft > aRight) lo = i + 1;
        else if ((m + n) % 2) return max(aLeft, bLeft);
        else return (max(aLeft, bLeft) + min(aRight, bRight)) / 2.0;
    }
    return 0.0;
}
''',
    pyd="print(_out(find_median(_ints(0), _ints(1))))",
    cppd='auto a = _ints(0), b = _ints(1);\ncout << _out(findMedian(a, b)) << "\\n";',
    tests=["1 3\n2", "1 2\n3 4", "\n1"],
    hidden=["2\n", "1 2 3 4 5\n6 7 8 9 10 11", "-5 3 6 12 15\n-12 -10 -6 -3 4 10", "1 1\n1 2"])

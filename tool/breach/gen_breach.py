"""Generates Skill Forge Breach Run content JSON (assets/breach/*.json).
Usage: py -I gen_breach.py <out_dir>
"""
import json, sys, os

OUT = sys.argv[1]

PY_PRE = "import sys\n"
CPP_PRE = """#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <stack>
#include <algorithm>
#include <cctype>
#include <climits>
using namespace std;
"""

def T(i, e, hidden=False):
    d = {"input": i, "expected": e}
    if hidden: d["hidden"] = True
    return d

def ints_line_py(name, call, fmt="print({r})"):
    return f"nums = [int(x) for x in sys.stdin.readline().split()]\n" + fmt.format(r=f"{name}({call})")

CPP_READ_INTS = """    string line; getline(cin, line);
    istringstream in(line); vector<int> nums; int x;
    while (in >> x) nums.push_back(x);
"""

code = []

code.append({
  "id": "code-sum-evens", "type": "code", "title": "Sum the Evens", "skill": "Arrays", "difficulty": 1,
  "prompt": "Return the sum of the even numbers in the list. An empty list sums to 0.\nInput: a list of integers.",
  "hint": "A number is even when n % 2 == 0.",
  "pseudocode": "Start total at 0.\nFor each number: if it is even, add it to total.\nReturn total.",
  "clarify": {"choices": ["Can the list be empty?", "Can the numbers be negative?", "What color should the output be?", "Do I have to use recursion?"], "answers": [0, 1]},
  "complexity": {"choices": ["O(1)", "O(log n)", "O(n)", "O(n²)"], "answer": 2},
  "explanation": "One pass over the list, adding each even number: O(n) time, O(1) extra space. Negative evens count too: -4 % 2 == 0.",
  "languages": {
    "python": {"prelude": PY_PRE,
      "starter": "def sum_evens(nums):\n    # your code here\n    pass\n",
      "halfCode": "def sum_evens(nums):\n    total = 0\n    for n in nums:\n        # add n to total if it is even\n        pass\n    return total\n",
      "solution": "def sum_evens(nums):\n    total = 0\n    for n in nums:\n        if n % 2 == 0:\n            total += n\n    return total\n",
      "driver": ints_line_py("sum_evens", "nums")},
    "cpp": {"prelude": CPP_PRE,
      "starter": "int sumEvens(const vector<int>& nums) {\n    // your code here\n    return 0;\n}\n",
      "halfCode": "int sumEvens(const vector<int>& nums) {\n    int total = 0;\n    for (int n : nums) {\n        // add n to total if it is even\n    }\n    return total;\n}\n",
      "solution": "int sumEvens(const vector<int>& nums) {\n    int total = 0;\n    for (int n : nums)\n        if (n % 2 == 0) total += n;\n    return total;\n}\n",
      "driver": "int main() {\n" + CPP_READ_INTS + "    cout << sumEvens(nums) << \"\\n\";\n}\n"},
  },
  "tests": [T("1 2 3 4", "6"), T("", "0"), T("-4 -3 7 10", "6"), T("5 7 9", "0", True), T("100", "100", True)],
})

code.append({
  "id": "code-palindrome", "type": "code", "title": "Palindrome Check", "skill": "Two pointers", "difficulty": 1,
  "prompt": "Return true if the string reads the same forwards and backwards, ignoring case and anything that isn't a letter or digit.\nInput: one line of text.",
  "hint": "Keep only letters and digits, lowercase them, then compare with the reverse (or walk two pointers inward).",
  "pseudocode": "Put a pointer at each end.\nSkip characters that aren't letters or digits.\nIf the lowercase characters differ, return false.\nMove both pointers inward; return true when they meet.",
  "clarify": {"choices": ["Should upper and lower case count as the same?", "Do spaces and punctuation count?", "Is the string sorted?", "Can I store it in a database?"], "answers": [0, 1]},
  "complexity": {"choices": ["O(1)", "O(n)", "O(n log n)", "O(n²)"], "answer": 1},
  "explanation": "Filter to letters and digits, lowercase, then compare ends moving inward. Each character is looked at once: O(n).",
  "languages": {
    "python": {"prelude": PY_PRE,
      "starter": "def is_palindrome(s):\n    # your code here\n    pass\n",
      "halfCode": "def is_palindrome(s):\n    clean = [c.lower() for c in s if c.isalnum()]\n    # compare clean with its reverse\n",
      "solution": "def is_palindrome(s):\n    clean = [c.lower() for c in s if c.isalnum()]\n    return clean == clean[::-1]\n",
      "driver": "s = sys.stdin.readline().rstrip('\\n')\nprint('true' if is_palindrome(s) else 'false')\n"},
    "cpp": {"prelude": CPP_PRE,
      "starter": "bool isPalindrome(const string& s) {\n    // your code here\n    return false;\n}\n",
      "halfCode": "bool isPalindrome(const string& s) {\n    int l = 0, r = (int)s.size() - 1;\n    while (l < r) {\n        // skip non letters/digits, then compare tolower(s[l]) and tolower(s[r])\n        l++; r--;\n    }\n    return true;\n}\n",
      "solution": "bool isPalindrome(const string& s) {\n    int l = 0, r = (int)s.size() - 1;\n    while (l < r) {\n        if (!isalnum((unsigned char)s[l])) { l++; continue; }\n        if (!isalnum((unsigned char)s[r])) { r--; continue; }\n        if (tolower((unsigned char)s[l]) != tolower((unsigned char)s[r])) return false;\n        l++; r--;\n    }\n    return true;\n}\n",
      "driver": "int main() {\n    string s; getline(cin, s);\n    cout << (isPalindrome(s) ? \"true\" : \"false\") << \"\\n\";\n}\n"},
  },
  "tests": [T("racecar", "true"), T("A man, a plan, a canal: Panama", "true"), T("hello", "false"),
            T("", "true", True), T("No 'x' in Nixon", "true", True), T("ab", "false", True)],
})

code.append({
  "id": "code-binary-search", "type": "code", "title": "Binary Search", "skill": "Binary search", "difficulty": 1,
  "prompt": "The list is sorted ascending with no repeats. Return the index of target, or -1 if it isn't there.\nInput: line 1 the list, line 2 the target.",
  "hint": "Keep lo and hi. Look at the middle; throw away the half that can't contain the target.",
  "pseudocode": "lo = 0, hi = last index.\nWhile lo <= hi: mid = (lo + hi) // 2.\nIf nums[mid] == target return mid.\nIf nums[mid] < target: lo = mid + 1, else hi = mid - 1.\nReturn -1.",
  "clarify": {"choices": ["Is the list sorted?", "What should I return if the target isn't there?", "Should I print every element?", "Can I change the target?"], "answers": [0, 1]},
  "complexity": {"choices": ["O(1)", "O(log n)", "O(n)", "O(n log n)"], "answer": 1},
  "explanation": "Each step halves the search range, so it takes O(log n) steps. Use mid + 1 and mid - 1 or the loop can get stuck.",
  "languages": {
    "python": {"prelude": PY_PRE,
      "starter": "def search(nums, target):\n    # your code here\n    return -1\n",
      "halfCode": "def search(nums, target):\n    lo, hi = 0, len(nums) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        # compare nums[mid] with target and move lo or hi\n        break\n    return -1\n",
      "solution": "def search(nums, target):\n    lo, hi = 0, len(nums) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if nums[mid] == target:\n            return mid\n        if nums[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n",
      "driver": "nums = [int(x) for x in sys.stdin.readline().split()]\ntarget = int(sys.stdin.readline())\nprint(search(nums, target))\n"},
    "cpp": {"prelude": CPP_PRE,
      "starter": "int search(const vector<int>& nums, int target) {\n    // your code here\n    return -1;\n}\n",
      "halfCode": "int search(const vector<int>& nums, int target) {\n    int lo = 0, hi = (int)nums.size() - 1;\n    while (lo <= hi) {\n        int mid = lo + (hi - lo) / 2;\n        // compare nums[mid] with target and move lo or hi\n        break;\n    }\n    return -1;\n}\n",
      "solution": "int search(const vector<int>& nums, int target) {\n    int lo = 0, hi = (int)nums.size() - 1;\n    while (lo <= hi) {\n        int mid = lo + (hi - lo) / 2;\n        if (nums[mid] == target) return mid;\n        if (nums[mid] < target) lo = mid + 1;\n        else hi = mid - 1;\n    }\n    return -1;\n}\n",
      "driver": "int main() {\n" + CPP_READ_INTS + "    int target; cin >> target;\n    cout << search(nums, target) << \"\\n\";\n}\n"},
  },
  "tests": [T("-1 0 3 5 9 12\n9", "4"), T("-1 0 3 5 9 12\n2", "-1"), T("5\n5", "0"),
            T("1 3 5 7 9 11 13\n13", "6", True), T("1 3 5 7 9 11 13\n1", "0", True), T("2 4\n5", "-1", True)],
})

code.append({
  "id": "code-two-sum", "type": "code", "title": "Two Sum", "skill": "Hashing", "difficulty": 2,
  "prompt": "Find the two positions whose numbers add up to target. There is exactly one answer and you can't use the same position twice. Return them as [i, j].\nInput: line 1 the list, line 2 the target. Output: the smaller index first.",
  "hint": "For each number, the partner you need is target - n. A dictionary of seen numbers tells you instantly if it exists.",
  "pseudocode": "seen = empty map (number -> index).\nFor each index i, number n:\n  if target - n is in seen: return [seen[target - n], i]\n  seen[n] = i",
  "clarify": {"choices": ["Is there always exactly one answer?", "Can I use the same element twice?", "Can I change the target value?", "Should the answer be printed in color?"], "answers": [0, 1]},
  "complexity": {"choices": ["O(n²)", "O(n log n)", "O(n)", "O(1)"], "answer": 2},
  "explanation": "Checking every pair is O(n²). A hash map of numbers already seen finds each partner in O(1), so one pass is O(n).",
  "languages": {
    "python": {"prelude": PY_PRE,
      "starter": "def two_sum(nums, target):\n    # your code here\n    return [0, 0]\n",
      "halfCode": "def two_sum(nums, target):\n    seen = {}\n    for i, n in enumerate(nums):\n        # if target - n was seen, return both indexes\n        seen[n] = i\n",
      "solution": "def two_sum(nums, target):\n    seen = {}\n    for i, n in enumerate(nums):\n        if target - n in seen:\n            return [seen[target - n], i]\n        seen[n] = i\n",
      "driver": "nums = [int(x) for x in sys.stdin.readline().split()]\ntarget = int(sys.stdin.readline())\ni, j = two_sum(nums, target)\nprint(min(i, j), max(i, j))\n"},
    "cpp": {"prelude": CPP_PRE,
      "starter": "vector<int> twoSum(const vector<int>& nums, int target) {\n    // your code here\n    return {0, 0};\n}\n",
      "halfCode": "vector<int> twoSum(const vector<int>& nums, int target) {\n    unordered_map<int, int> seen;\n    for (int i = 0; i < (int)nums.size(); i++) {\n        // if target - nums[i] was seen, return both indexes\n        seen[nums[i]] = i;\n    }\n    return {};\n}\n",
      "solution": "vector<int> twoSum(const vector<int>& nums, int target) {\n    unordered_map<int, int> seen;\n    for (int i = 0; i < (int)nums.size(); i++) {\n        auto it = seen.find(target - nums[i]);\n        if (it != seen.end()) return {it->second, i};\n        seen[nums[i]] = i;\n    }\n    return {};\n}\n",
      "driver": "int main() {\n" + CPP_READ_INTS + "    int target; cin >> target;\n    vector<int> r = twoSum(nums, target);\n    if (r.size() < 2) { cout << \"none\\n\"; return 0; }\n    cout << min(r[0], r[1]) << \" \" << max(r[0], r[1]) << \"\\n\";\n}\n"},
  },
  "tests": [T("2 7 11 15\n9", "0 1"), T("3 2 4\n6", "1 2"), T("3 3\n6", "0 1"),
            T("-1 -2 -3 -4 -5\n-8", "2 4", True), T("1 5 9 14 20\n23", "2 3", True)],
})

code.append({
  "id": "code-valid-parens", "type": "code", "title": "Valid Brackets", "skill": "Stacks", "difficulty": 2,
  "prompt": "Return true if every bracket in the string is closed by the same type in the right order. Brackets are ( ) [ ] { }.\nInput: one line.",
  "hint": "Push opening brackets on a stack. A closing bracket must match the top of the stack.",
  "pseudocode": "stack = empty.\nFor each char: if opening, push it.\nIf closing: if stack empty or top doesn't match, return false; else pop.\nReturn stack is empty.",
  "clarify": {"choices": ["Which bracket types can appear?", "Can the string be empty?", "Do I need to fix the brackets?", "Can I sort the string first?"], "answers": [0, 1]},
  "complexity": {"choices": ["O(1)", "O(n)", "O(n log n)", "O(n²)"], "answer": 1},
  "explanation": "A stack remembers the open brackets in order. Each character is pushed or popped once: O(n). Leftover open brackets also mean invalid.",
  "languages": {
    "python": {"prelude": PY_PRE,
      "starter": "def is_valid(s):\n    # your code here\n    pass\n",
      "halfCode": "def is_valid(s):\n    pairs = {')': '(', ']': '[', '}': '{'}\n    stack = []\n    for c in s:\n        # push openers, check closers against stack[-1]\n        pass\n    return not stack\n",
      "solution": "def is_valid(s):\n    pairs = {')': '(', ']': '[', '}': '{'}\n    stack = []\n    for c in s:\n        if c in '([{':\n            stack.append(c)\n        elif c in pairs:\n            if not stack or stack.pop() != pairs[c]:\n                return False\n    return not stack\n",
      "driver": "s = sys.stdin.readline().rstrip('\\n')\nprint('true' if is_valid(s) else 'false')\n"},
    "cpp": {"prelude": CPP_PRE,
      "starter": "bool isValid(const string& s) {\n    // your code here\n    return false;\n}\n",
      "halfCode": "bool isValid(const string& s) {\n    stack<char> st;\n    for (char c : s) {\n        // push openers, check closers against st.top()\n    }\n    return st.empty();\n}\n",
      "solution": "bool isValid(const string& s) {\n    stack<char> st;\n    for (char c : s) {\n        if (c == '(' || c == '[' || c == '{') { st.push(c); continue; }\n        char want = c == ')' ? '(' : c == ']' ? '[' : c == '}' ? '{' : 0;\n        if (!want) continue;\n        if (st.empty() || st.top() != want) return false;\n        st.pop();\n    }\n    return st.empty();\n}\n",
      "driver": "int main() {\n    string s; getline(cin, s);\n    cout << (isValid(s) ? \"true\" : \"false\") << \"\\n\";\n}\n"},
  },
  "tests": [T("()", "true"), T("()[]{}", "true"), T("(]", "false"),
            T("([{}])", "true", True), T("((", "false", True), T(")(", "false", True), T("", "true", True)],
})

code.append({
  "id": "code-max-subarray", "type": "code", "title": "Max Subarray", "skill": "Dynamic programming", "difficulty": 2,
  "prompt": "Return the largest sum of a contiguous, non-empty run of numbers.\nInput: a list of integers (at least one).",
  "hint": "Kadane: at each number, either extend the current run or start fresh from this number.",
  "pseudocode": "best = cur = nums[0].\nFor each next n: cur = max(n, cur + n); best = max(best, cur).\nReturn best.",
  "clarify": {"choices": ["Can all the numbers be negative?", "Must the run be non-empty?", "Can I reorder the numbers?", "Should I return the list sorted?"], "answers": [0, 1]},
  "complexity": {"choices": ["O(n)", "O(n log n)", "O(n²)", "O(2ⁿ)"], "answer": 0},
  "explanation": "Kadane's algorithm keeps the best sum ending here. If the running sum hurts, start over. One pass: O(n). Start from nums[0] (not 0) so all-negative lists work.",
  "languages": {
    "python": {"prelude": PY_PRE,
      "starter": "def max_subarray(nums):\n    # your code here\n    return 0\n",
      "halfCode": "def max_subarray(nums):\n    best = cur = nums[0]\n    for n in nums[1:]:\n        # extend the run or start fresh, then update best\n        pass\n    return best\n",
      "solution": "def max_subarray(nums):\n    best = cur = nums[0]\n    for n in nums[1:]:\n        cur = max(n, cur + n)\n        best = max(best, cur)\n    return best\n",
      "driver": ints_line_py("max_subarray", "nums")},
    "cpp": {"prelude": CPP_PRE,
      "starter": "int maxSubarray(const vector<int>& nums) {\n    // your code here\n    return 0;\n}\n",
      "halfCode": "int maxSubarray(const vector<int>& nums) {\n    int best = nums[0], cur = nums[0];\n    for (size_t i = 1; i < nums.size(); i++) {\n        // extend the run or start fresh, then update best\n    }\n    return best;\n}\n",
      "solution": "int maxSubarray(const vector<int>& nums) {\n    int best = nums[0], cur = nums[0];\n    for (size_t i = 1; i < nums.size(); i++) {\n        cur = max(nums[i], cur + nums[i]);\n        best = max(best, cur);\n    }\n    return best;\n}\n",
      "driver": "int main() {\n" + CPP_READ_INTS + "    cout << maxSubarray(nums) << \"\\n\";\n}\n"},
  },
  "tests": [T("-2 1 -3 4 -1 2 1 -5 4", "6"), T("1", "1"), T("5 4 -1 7 8", "23"),
            T("-3 -1 -2", "-1", True), T("2 -1 2 -1 2", "4", True)],
})

code.append({
  "id": "code-move-zeros", "type": "code", "title": "Move Zeros", "skill": "Two pointers", "difficulty": 2,
  "prompt": "Move every 0 to the end while keeping the other numbers in their original order. Return the list.\nInput: a list of integers.",
  "hint": "Walk the list with a 'write' position. Copy each non-zero forward, then fill the rest with zeros.",
  "pseudocode": "write = 0.\nFor each n: if n != 0, nums[write] = n, write += 1.\nFill nums[write:] with 0.\nReturn nums.",
  "clarify": {"choices": ["Must the non-zero numbers keep their order?", "Can I return a new list, or must it be in place?", "Should zeros go to the front?", "Can I sort the list?"], "answers": [0, 1]},
  "complexity": {"choices": ["O(1)", "O(n)", "O(n log n)", "O(n²)"], "answer": 1},
  "explanation": "A write pointer copies non-zeros forward in one pass, then zeros fill the tail: O(n) time and O(1) extra space.",
  "languages": {
    "python": {"prelude": PY_PRE,
      "starter": "def move_zeros(nums):\n    # your code here\n    return nums\n",
      "halfCode": "def move_zeros(nums):\n    write = 0\n    for n in nums:\n        # copy non-zero n to nums[write]\n        pass\n    # fill the rest with zeros\n    return nums\n",
      "solution": "def move_zeros(nums):\n    write = 0\n    for n in nums:\n        if n != 0:\n            nums[write] = n\n            write += 1\n    for i in range(write, len(nums)):\n        nums[i] = 0\n    return nums\n",
      "driver": "nums = [int(x) for x in sys.stdin.readline().split()]\nprint(' '.join(map(str, move_zeros(nums))))\n"},
    "cpp": {"prelude": CPP_PRE,
      "starter": "vector<int> moveZeros(vector<int> nums) {\n    // your code here\n    return nums;\n}\n",
      "halfCode": "vector<int> moveZeros(vector<int> nums) {\n    size_t write = 0;\n    for (int n : nums) {\n        // copy non-zero n to nums[write]\n    }\n    // fill the rest with zeros\n    return nums;\n}\n",
      "solution": "vector<int> moveZeros(vector<int> nums) {\n    size_t write = 0;\n    for (size_t i = 0; i < nums.size(); i++)\n        if (nums[i] != 0) nums[write++] = nums[i];\n    while (write < nums.size()) nums[write++] = 0;\n    return nums;\n}\n",
      "driver": "int main() {\n" + CPP_READ_INTS + "    vector<int> r = moveZeros(nums);\n    for (size_t i = 0; i < r.size(); i++) cout << (i ? \" \" : \"\") << r[i];\n    cout << \"\\n\";\n}\n"},
  },
  "tests": [T("0 1 0 3 12", "1 3 12 0 0"), T("0", "0"), T("1 2 3", "1 2 3"),
            T("0 0 1", "1 0 0", True), T("4 0 5 0 0 6", "4 5 6 0 0 0", True)],
})

code.append({
  "id": "code-longest-unique", "type": "code", "title": "Longest Unique Run", "skill": "Sliding window", "difficulty": 3,
  "prompt": "Return the length of the longest substring with no repeated characters.\nInput: one line of text (spaces count as characters).",
  "hint": "Slide a window. When a character repeats, move the window's left edge just past its last position.",
  "pseudocode": "last = map(char -> last index), left = 0, best = 0.\nFor i, c in s:\n  if c in last and last[c] >= left: left = last[c] + 1\n  last[c] = i; best = max(best, i - left + 1)\nReturn best.",
  "clarify": {"choices": ["Should I return the substring or just its length?", "Which characters can appear (letters, spaces, symbols)?", "Can I sort the characters first?", "Can I delete duplicates from the input?"], "answers": [0, 1]},
  "complexity": {"choices": ["O(n)", "O(n log n)", "O(n²)", "O(n³)"], "answer": 0},
  "explanation": "A sliding window with a map of last-seen positions never moves backwards, so each character is processed once: O(n). Checking every substring would be O(n³).",
  "languages": {
    "python": {"prelude": PY_PRE,
      "starter": "def longest_unique(s):\n    # your code here\n    return 0\n",
      "halfCode": "def longest_unique(s):\n    last = {}\n    left = best = 0\n    for i, c in enumerate(s):\n        # if c is inside the window, move left past its last position\n        last[c] = i\n        best = max(best, i - left + 1)\n    return best\n",
      "solution": "def longest_unique(s):\n    last = {}\n    left = best = 0\n    for i, c in enumerate(s):\n        if c in last and last[c] >= left:\n            left = last[c] + 1\n        last[c] = i\n        best = max(best, i - left + 1)\n    return best\n",
      "driver": "s = sys.stdin.readline().rstrip('\\n')\nprint(longest_unique(s))\n"},
    "cpp": {"prelude": CPP_PRE,
      "starter": "int longestUnique(const string& s) {\n    // your code here\n    return 0;\n}\n",
      "halfCode": "int longestUnique(const string& s) {\n    unordered_map<char, int> last;\n    int left = 0, best = 0;\n    for (int i = 0; i < (int)s.size(); i++) {\n        // if s[i] is inside the window, move left past its last position\n        last[s[i]] = i;\n        best = max(best, i - left + 1);\n    }\n    return best;\n}\n",
      "solution": "int longestUnique(const string& s) {\n    unordered_map<char, int> last;\n    int left = 0, best = 0;\n    for (int i = 0; i < (int)s.size(); i++) {\n        auto it = last.find(s[i]);\n        if (it != last.end() && it->second >= left) left = it->second + 1;\n        last[s[i]] = i;\n        best = max(best, i - left + 1);\n    }\n    return best;\n}\n",
      "driver": "int main() {\n    string s; getline(cin, s);\n    cout << longestUnique(s) << \"\\n\";\n}\n"},
  },
  "tests": [T("abcabcbb", "3"), T("bbbbb", "1"), T("pwwkew", "3"),
            T("", "0", True), T("dvdf", "3", True), T("abba", "2", True)],
})

# Vague version shown during Clarify; the full prompt is the reward for asking.
BRIEFS = {
  "code-sum-evens": "Add up the even numbers in a list.",
  "code-palindrome": "Check whether a piece of text is a palindrome.",
  "code-binary-search": "Find where a target number sits in a list.",
  "code-two-sum": "Find two numbers in a list that add up to a target.",
  "code-valid-parens": "Check whether the brackets in a string are balanced.",
  "code-max-subarray": "Find the biggest sum you can make from a run of numbers in a list.",
  "code-move-zeros": "Move the zeros in a list to the end.",
  "code-longest-unique": "Find the longest stretch of text with no repeated characters.",
}
# Clarify questions: the first two are the ones worth asking (the app shuffles them).
# The wrong ones sound reasonable but don't change the answer, or are choices for you to make.
CLARIFY = {
  "code-sum-evens": (
    ["Can the list be empty?", "Can the numbers be negative?",
     "Should I use a loop or a built-in like sum()?", "Will the list fit in memory?"],
    "Loop vs sum() is your choice, and a list of ints always fits. An empty list needs a defined answer, and negatives catch "
    "the classic bug: in C++ -3 % 2 is -1, so testing x % 2 == 1 misses negative odd numbers."),
  "code-palindrome": (
    ["Should upper and lower case count as the same?", "Do spaces and punctuation count?",
     "Can the text contain more than one line?", "Should I use two pointers or reverse the string?"],
    "The input is a single line, and two pointers vs reversing is your design choice. Case and punctuation change the answer: "
    "\"A man, a plan\" is only a palindrome if you ignore them."),
  "code-binary-search": (
    ["Is the list sorted?", "What should I return if the target isn't there?",
     "Can the list be empty?", "Should I write it recursively or with a loop?"],
    "An empty list falls out of a correct loop on its own, and recursion vs a loop is your choice. Binary search only works "
    "on a sorted list, and the missing case needs an agreed return value (-1)."),
  "code-two-sum": (
    ["Is there always exactly one answer?", "Can I use the same element twice?",
     "Can the numbers be negative?", "Is the list sorted?"],
    "A hash map handles negatives and unsorted lists the same way, so those don't change your plan. Knowing there's exactly one "
    "answer, and that one position can't be used twice, decide what you return and how you check."),
  "code-valid-parens": (
    ["Which bracket types can appear?", "Can the string be empty?",
     "Can I just count the opening and closing brackets?", "Should I return where the first error is?"],
    "Counting fails on \"([)]\", which is why you need a stack, and only true/false is asked. The bracket types decide the "
    "matching rules, and the empty string needs an agreed answer (true)."),
  "code-max-subarray": (
    ["Can all the numbers be negative?", "Must the run be non-empty?",
     "Should I return where the run starts and ends?", "Can the list have just one number?"],
    "Only the sum is asked, and one number is just a short list. An all-negative list and the non-empty rule together decide "
    "whether the answer can be 0, the bug most people hit."),
  "code-move-zeros": (
    ["Must the non-zero numbers keep their order?", "Can I return a new list, or must it be in place?",
     "Can the list contain negative numbers?", "Should I count how many zeros moved?"],
    "Negative numbers move like any other non-zero, and only the list is checked. Keeping the order rules out sorting or "
    "swapping from the ends, and in place vs a new list changes how much memory you can use."),
  "code-longest-unique": (
    ["Should I return the substring or just its length?", "Which characters can appear (letters, spaces, symbols)?",
     "Can the text be empty?", "Should I use a set or a dictionary?"],
    "Empty text just gives 0 with any sliding window, and set vs dictionary is your choice. The output (length vs text) and the "
    "character set (spaces count!) change what you return and how you track what you've seen."),
}
for c in code:
    c["brief"] = BRIEFS[c["id"]]
    ask, why = CLARIFY[c["id"]]
    c["clarify"] = {"choices": ask, "answers": [0, 1]}
    c["clarifyWhy"] = why

# ---------------------------------------------------------------- quick rooms
def Q(id, type, skill, prompt, choices, answer, explanation, hint, code=None, language=None, difficulty=1):
    d = {"id": id, "type": type, "skill": skill, "difficulty": difficulty, "prompt": prompt,
         "choices": choices, "answer": answer, "explanation": explanation, "hint": hint}
    if code is not None: d["code"] = code
    if language: d["language"] = language
    return d

quick = [
  Q("bigo-nested", "big_o", "Complexity", "Time complexity of this code?", ["O(n)", "O(n log n)", "O(n²)", "O(2ⁿ)"], 2,
    "The inner loop runs n times for each of n outer iterations: n × n = O(n²).", "Count how many times the innermost line runs.",
    code="for i in range(n):\n    for j in range(n):\n        total += i * j"),
  Q("bigo-binary", "big_o", "Complexity", "Time complexity of binary search on a sorted list of n items?", ["O(1)", "O(log n)", "O(n)", "O(n log n)"], 1,
    "Each step halves the remaining range, so it takes about log₂(n) steps.", "How many times can you halve n before reaching 1?"),
  Q("bigo-mergesort", "big_o", "Complexity", "Time complexity of merge sort on n items?", ["O(n)", "O(n log n)", "O(n²)", "O(log n)"], 1,
    "log n levels of splitting, and each level merges all n items: O(n log n).", "Think: how many levels, and how much work per level?"),
  Q("bigo-hash", "big_o", "Complexity", "Average time to look up a key in a hash map?", ["O(1)", "O(log n)", "O(n)", "O(n²)"], 0,
    "Hashing jumps straight to the bucket: O(1) on average (O(n) worst case with many collisions).", "Hash maps don't search item by item."),
  Q("bigo-fib", "big_o", "Complexity", "Time complexity of this naive Fibonacci?", ["O(n)", "O(n²)", "O(2ⁿ)", "O(log n)"], 2,
    "Each call makes two more calls, so the call tree roughly doubles every level: exponential, O(2ⁿ). Memoization brings it to O(n).", "Draw the call tree for fib(5).",
    code="def fib(n):\n    if n < 2:\n        return n\n    return fib(n - 1) + fib(n - 2)", difficulty=2),
  Q("bigo-space", "big_o", "Complexity", "Extra space used when reversing a list in place with two pointers?", ["O(1)", "O(log n)", "O(n)", "O(n²)"], 0,
    "Only two index variables are used, whatever the list size: O(1) extra space.", "In place means you don't build a second list."),

  Q("po-py-reverse", "predict_output", "Two pointers", "What does this print?", ["[4, 3, 2, 1]", "[1, 2, 3, 4]", "[4, 2, 3, 1]", "Error"], 0,
    "Swaps from both ends toward the middle (two swaps for four items), so the list is reversed.", "How many times does the loop run for 4 items?",
    code="nums = [1, 2, 3, 4]\nl, r = 0, len(nums) - 1\nwhile l < r:\n    nums[l], nums[r] = nums[r], nums[l]\n    l += 1\n    r -= 1\nprint(nums)", language="python"),
  Q("po-py-default", "predict_output", "Python gotchas", "What does this print?", ["[2]", "[1, 2]", "[2, 1]", "Error"], 1,
    "The default list is created once, when the function is defined, and shared by every call. add(1) left 1 in it.", "When is the default value created?",
    code="def add(item, bag=[]):\n    bag.append(item)\n    return bag\n\nadd(1)\nprint(add(2))", language="python", difficulty=2),
  Q("po-py-dict", "predict_output", "Python basics", "What does this print?", ["{'bb': 2, 'ccc': 3}", "{'a': 1, 'bb': 2, 'ccc': 3}", "[2, 3]", "{2: 'bb', 3: 'ccc'}"], 0,
    "A dict comprehension maps each word to its length, keeping only words longer than 1.", "Which words pass the if?",
    code='words = ["a", "bb", "ccc"]\nprint({w: len(w) for w in words if len(w) > 1})', language="python"),
  Q("po-py-slice", "predict_output", "Strings", "What does this print?", ["ter iew", "nte iew", "ter view", "erv iew"], 0,
    "s[2:5] takes indexes 2, 3, 4 = 'ter'. s[-3:] takes the last three characters = 'iew'.", "Slices stop before the end index.",
    code='s = "interview"\nprint(s[2:5], s[-3:])', language="python"),
  Q("po-cpp-ref", "predict_output", "References", "What does this print?", ["5", "8", "3", "Compile error"], 1,
    "r is a reference: another name for x. Adding to r adds to x.", "A reference is an alias, not a copy.",
    code="int x = 5;\nint& r = x;\nr += 3;\ncout << x;", language="cpp"),
  Q("po-cpp-sort", "predict_output", "STL", "What does this print?", ["3 1 2 ", "1 2 3 ", "3 2 1 ", "2 1 3 "], 1,
    "std::sort orders ascending by default.", "Default sort order?",
    code="vector<int> v = {3, 1, 2};\nsort(v.begin(), v.end());\nfor (int n : v) cout << n << \" \";", language="cpp"),
  Q("po-cpp-intdiv", "predict_output", "C++ basics", "What does this print?", ["3.5 1", "3 1", "4 1", "3 0"], 1,
    "Dividing two ints truncates: 7 / 2 = 3. The remainder 7 % 2 = 1.", "Both operands are int.",
    code="int a = 7, b = 2;\ncout << a / b << \" \" << a % b;", language="cpp"),
  Q("po-cpp-byvalue", "predict_output", "C++ basics", "What does this print?", ["1", "2", "0", "Undefined"], 0,
    "bump gets a copy of x. Changing the copy doesn't touch x. Use int& n to change the caller's variable.", "Is n a copy or a reference?",
    code="void bump(int n) { n++; }\n\nint main() {\n    int x = 1;\n    bump(x);\n    cout << x;\n}", language="cpp"),

  Q("sb-py-maxloop", "spot_bug", "Off by one", "Click the line with the bug.", [], 3,
    "range(1, len(nums) - 1) stops one early, so the last element is never checked. It should be range(1, len(nums)).", "Try nums = [1, 5].",
    code="def find_max(nums):\n    best = nums[0]\n    for i in range(1, len(nums) - 1):\n        if nums[i] > best:\n            best = nums[i]\n    return best", language="python"),
  Q("sb-py-bsearch", "spot_bug", "Binary search", "Click the line with the bug.", [], 8,
    "lo = mid can loop forever when lo and hi are next to each other. It must be lo = mid + 1.", "Trace nums = [1, 3], target = 3.",
    code="def search(nums, target):\n    lo, hi = 0, len(nums) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if nums[mid] == target:\n            return mid\n        elif nums[mid] < target:\n            lo = mid\n        else:\n            hi = mid - 1\n    return -1", language="python", difficulty=2),
  Q("sb-cpp-uninit", "spot_bug", "C++ basics", "Click the line with the bug.", [], 2,
    "total is never initialized, so it starts with garbage. Write int total = 0;", "What value does total start with?",
    code="int sum(const vector<int>& v) {\n    int total;\n    for (int n : v) total += n;\n    return total;\n}", language="cpp"),
  Q("sb-cpp-dangling", "spot_bug", "Memory", "Click the line with the bug.", [], [2, 4],
    "arr lives on the stack and is destroyed when the function returns, so the returned pointer dangles. Return a std::vector<int> instead.", "Where does arr live, and when does it die?",
    code="int* makeArray(int n) {\n    int arr[100];\n    for (int i = 0; i < n; i++) arr[i] = i;\n    return arr;\n}", language="cpp", difficulty=2),

  Q("sql-groupby", "sql", "SQL", "Table employees(name, dept, salary). Which query returns how many employees are in each department?",
    ["SELECT dept, COUNT(*) FROM employees GROUP BY dept;", "SELECT dept, COUNT(*) FROM employees;", "SELECT COUNT(dept) FROM employees ORDER BY dept;", "SELECT dept FROM employees WHERE COUNT(*) > 0;"], 0,
    "GROUP BY makes one row per department, and COUNT(*) counts the rows in each group.", "You need one row per department."),
  Q("sql-having", "sql", "SQL", "Which query lists departments whose average salary is over 80000?",
    ["SELECT dept FROM employees WHERE AVG(salary) > 80000;", "SELECT dept FROM employees GROUP BY dept HAVING AVG(salary) > 80000;", "SELECT dept, AVG(salary) > 80000 FROM employees;", "SELECT dept FROM employees ORDER BY AVG(salary) > 80000;"], 1,
    "WHERE filters rows before grouping and can't use AVG. HAVING filters groups after GROUP BY.", "Filtering on an aggregate needs a different keyword than WHERE."),
  Q("sql-inner", "sql", "SQL joins", "Table A has ids 1, 2, 3. Table B has ids 2, 3, 4. What does this return?", ["1", "2", "3", "6"], 1,
    "INNER JOIN keeps only ids found in both tables: 2 and 3.", "Which ids appear in both?",
    code="SELECT COUNT(*)\nFROM A INNER JOIN B ON A.id = B.id;"),
  Q("sql-left", "sql", "SQL joins", "Same tables: A has ids 1, 2, 3 and B has 2, 3, 4. What does this return?", ["2", "3", "4", "6"], 1,
    "LEFT JOIN keeps every row of A (1, 2, 3); id 1 just gets NULLs for B's columns.", "LEFT JOIN keeps all rows from the left table.",
    code="SELECT COUNT(*)\nFROM A LEFT JOIN B ON A.id = B.id;", difficulty=2),
  Q("sql-inject", "sql", "SQL security", "Which way of running this query is safe from SQL injection?",
    ["cur.execute(\"SELECT * FROM users WHERE name = '\" + name + \"'\")", "cur.execute(\"SELECT * FROM users WHERE name = %s\", (name,))", "cur.execute(f\"SELECT * FROM users WHERE name = '{name}'\")", "cur.execute(\"SELECT * FROM users WHERE name = '%s'\" % name)"], 1,
    "Parameterized queries send the value separately from the SQL, so input can't change the query. All the others paste user input into the SQL text.", "Look for the one that doesn't build the SQL string with user input."),

  Q("cc-race", "concurrency", "Concurrency", "Two threads run work() at the same time. What is counter afterwards?", ["Always 200000", "Can be less than 200000", "Always 100000", "Compile error"], 1,
    "counter++ is read, add, write. Two threads can interleave and lose updates: a race condition. Use std::atomic<int> or a mutex.", "Is counter++ one step or several?",
    code="int counter = 0;\n\nvoid work() {\n    for (int i = 0; i < 100000; i++) counter++;\n}", language="cpp", difficulty=2),
  Q("cc-deadlock", "concurrency", "Concurrency", "Thread 1 locks A then B. Thread 2 locks B then A. What can happen?", ["Deadlock: each waits for the other forever", "They both run faster", "The data is copied twice", "Nothing: locks prevent every problem"], 0,
    "Each thread holds one lock and waits for the other's. Fix: always take locks in the same order (or lock both at once).", "What if each thread grabs its first lock at the same moment?"),
  Q("cc-mutex", "concurrency", "Concurrency", "What does a mutex guarantee?", ["Only one thread runs the protected section at a time", "Threads run in the order they were created", "The program uses less memory", "Variables can't change"], 0,
    "A mutex (mutual exclusion) lets one thread at a time into the critical section.", "Mutual exclusion."),

  Q("lt-py-default", "lang_trivia", "Python gotchas", "Why is def f(x, items=[]) risky?", ["The default list is created once and shared between calls", "Lists can't be default values", "It makes the function slower", "It turns items into a tuple"], 0,
    "Default values are evaluated once at definition time. Use items=None and create the list inside.", "When is the default created?", language="python"),
  Q("lt-py-gen", "lang_trivia", "Python generators", "What does a generator (using yield) save compared with returning a full list?", ["Memory: it produces values one at a time", "CPU: it runs in parallel", "Disk space", "Nothing, it's just syntax"], 0,
    "Generators are lazy: they compute the next value only when asked, so a huge sequence never sits in memory at once.", "Think about a billion values.", language="python"),
  Q("lt-py-gil", "lang_trivia", "Python threads", "In CPython, why don't threads speed up CPU-heavy work?", ["The GIL lets only one thread run Python bytecode at a time", "Threads aren't supported in Python", "Python always uses one CPU core for everything", "Threads only work on Linux"], 0,
    "The Global Interpreter Lock serializes Python bytecode. Use multiprocessing for CPU-bound work; threads still help with waiting on I/O.", "Three letters.", language="python", difficulty=2),
  Q("lt-cpp-raii", "lang_trivia", "C++ RAII", "What is RAII?", ["Tying a resource to an object's lifetime so its destructor releases it", "A rule that every class needs a copy constructor", "A way to allocate arrays at runtime", "Random Access Iterator Interface"], 0,
    "Resource Acquisition Is Initialization: constructors acquire, destructors release, so cleanup happens even when exceptions are thrown. std::unique_ptr and std::lock_guard use it.", "Think about destructors.", language="cpp"),
  Q("lt-cpp-ref", "lang_trivia", "References", "Which is true about pointers vs references?", ["A reference must be bound when created and can't be re-pointed; a pointer can be null and reassigned", "References can be null; pointers can't", "They are exactly the same", "Pointers can't be passed to functions"], 0,
    "References are aliases bound once. Pointers are variables holding an address: they can be null, reassigned, and need * to dereference.", "Can you have a null reference?", language="cpp"),
  Q("lt-cpp-leak", "lang_trivia", "Memory", "Which replacement for Widget* w = new Widget(); prevents a leak?", ["auto w = std::make_unique<Widget>();", "Widget* w = (Widget*)malloc(sizeof(Widget));", "static Widget* w = new Widget();", "Widget* w = new Widget[1];"], 0,
    "unique_ptr deletes the Widget automatically when it goes out of scope.", "Smart pointer.", language="cpp"),

  Q("api-401", "api", "HTTP", "A request arrives without a valid login token. Best status code?", ["200 OK", "401 Unauthorized", "404 Not Found", "500 Internal Server Error"], 1,
    "401 means 'not authenticated'. 403 is for a logged-in user who isn't allowed.", "Who are you? vs. Are you allowed?"),
  Q("api-put", "api", "REST", "Which method should create-or-replace a resource at a known URL, safely repeatable (idempotent)?", ["GET", "POST", "PUT", "PATCH"], 2,
    "PUT replaces the resource at that URL; sending it twice gives the same result. POST usually creates a new item each time.", "Idempotent = same result if repeated."),
  Q("api-url", "api", "Networking", "You type a URL and press Enter. What happens first?", ["DNS lookup to find the server's IP address", "The server renders HTML", "The browser runs the page's JavaScript", "A TCP connection to 127.0.0.1"], 0,
    "The browser needs an IP address before it can connect: DNS first, then TCP and TLS, then the HTTP request.", "You can't connect to a name."),
  Q("api-429", "api", "HTTP", "Your API client starts getting 429 responses. What does that mean?", ["You're being rate limited: too many requests", "The server crashed", "The URL doesn't exist", "Your login expired"], 0,
    "429 Too Many Requests: slow down, and respect the Retry-After header if it's sent.", "Too many…"),

  Q("gl-reset", "git_linux", "Git", "Undo your last commit but keep its changes in your files.", ["git reset --soft HEAD~1", "git reset --hard HEAD~1", "git checkout main", "git clean -fd"], 0,
    "--soft moves the branch back one commit and leaves the changes staged. --hard would throw the changes away.", "Which reset keeps your work?"),
  Q("gl-chmod", "git_linux", "Linux", "What does chmod 644 file.txt give?", ["Owner read and write; everyone else read only", "Everyone read, write and execute", "Owner execute only", "Nobody can read it"], 0,
    "6 = read (4) + write (2) for the owner; 4 = read for group and others.", "4 = read, 2 = write, 1 = execute."),
  Q("gl-top", "git_linux", "Linux", "Which command shows the processes using the most CPU right now?", ["top", "ls -la", "chmod", "grep"], 0,
    "top (or htop) shows live CPU and memory use per process.", "It's at the top."),
  Q("gl-secret", "git_linux", "Git security", "You pushed a commit containing a real password. First step?", ["Change (rotate) the password immediately", "git commit --amend", "Delete the repository", "Make the repo private"], 0,
    "Assume it's already been copied. Rotate it first, then clean the history and add secret scanning.", "The secret is already out."),

  Q("sec-sqli", "security", "Security", "What is the vulnerability here?", ["SQL injection", "Cross-site scripting", "Buffer overflow", "Race condition"], 0,
    "User input is pasted straight into SQL. Input like ' OR '1'='1 changes the query. Use parameterized queries.", "What if name contains a quote?",
    code="query = \"SELECT * FROM users WHERE name = '\" + name + \"'\"\ndb.execute(query)"),
  Q("sec-apikey", "security", "Security", "Where should a server app's API key live?", ["An environment variable or secrets manager", "Hard-coded in the source code", "In the README", "In the browser's JavaScript"], 0,
    "Keep secrets out of code and repos; load them from the environment or a secrets manager, and rotate them.", "Not anywhere that gets committed."),
  Q("sec-passwords", "security", "Security", "How should user passwords be stored?", ["A slow salted hash such as bcrypt or Argon2", "Encrypted with a key in the config file", "Plain text in a locked database", "A single SHA-256 hash"], 0,
    "Slow, salted hashes make stolen hashes expensive to crack. Fast hashes like plain SHA-256 can be brute-forced quickly.", "You should never be able to get the password back."),
]

# ---------------------------------------------------------------- heavier rooms
heavy = [
  Q("st-disagree", "story", "Behavioral", "\"Tell me about a time you disagreed with a teammate.\" Which answer is strongest?", [
    "I did it my way because I was right, and it worked out fine.",
    "On a class project a teammate wanted to rewrite our backend a week before the demo. I needed us to ship on time. I asked for his reasons, we listed the risks together, and agreed to rewrite it after the demo while I added tests to the old code. We shipped on time, then did the rewrite with no new bugs.",
    "I don't really disagree with people.",
    "We argued a lot and eventually the teacher picked one of our ideas."], 1,
    "It follows STAR: Situation (rewrite before the demo), Task (ship on time), Action (listened, weighed risks, compromised), Result (shipped, then rewrote safely).", "Look for Situation, Task, Action, Result."),
  Q("st-mistake", "story", "Behavioral", "\"Tell me about a mistake you made.\" Which answer is strongest?", [
    "I can't think of one, I'm careful.",
    "I once missed a deadline, but it was really my manager's fault.",
    "I pushed a config change without testing that took the staging site down for an hour. I rolled it back, told the team what happened, and added a check that validates configs before deploy. It hasn't happened since.",
    "I make mistakes all the time, everyone does."], 2,
    "Strong answers own the mistake, show the fix, and show what changed so it doesn't happen again.", "Ownership, fix, lesson."),
  Q("st-why", "story", "Behavioral", "\"Why do you want this job?\" Which answer is strongest?", [
    "I need a job and you're hiring.",
    "Your team builds developer tools, and I've used your CLI in two projects. I want to work on tools other engineers rely on, and the role's focus on Python and testing matches what I've been building.",
    "I heard the pay is good.",
    "I've wanted to work at a big company my whole life."], 1,
    "Specific to the company, connects your skills to the role, and shows real interest.", "Which one could only be said about this company?"),
  Q("st-star", "story", "Behavioral", "In a STAR answer, which part should usually be the longest?", ["Situation", "Task", "Action", "Result"], 2,
    "Interviewers want to hear what YOU did. Keep the setup short and spend most of the time on your actions, then close with a measurable result.", "What does the interviewer most want to learn?"),

  Q("bi-average", "break_it", "Edge cases", "This should return the average. Select every input that breaks it (crash or wrong answer).", ["[]", "[2, 4]", "[5]", "[-1, 1]"], [0],
    "An empty list divides by zero. The others work: [-1, 1] averages to 0.0, which is correct.", "What's len([])?",
    code="def average(nums):\n    return sum(nums) / len(nums)", language="python"),
  Q("bi-second", "break_it", "Edge cases", "This should return the second largest DISTINCT value. Select every input that breaks it.", ["[3, 1, 2]", "[5]", "[4, 4]", "[1, 9, 9]"], [1, 2, 3],
    "[5] crashes (no nums[-2]). [4, 4] returns 4 though there is no second distinct value. [1, 9, 9] returns 9 instead of 1. It also sorts the caller's list as a side effect.", "Duplicates and tiny lists.",
    code="def second_largest(nums):\n    nums.sort()\n    return nums[-2]", language="python", difficulty=2),
  Q("bi-max", "break_it", "Edge cases", "This should return the largest value. Select every input that breaks it.", ["{3, 7, 2}", "{-5, -2, -9}", "{}", "{0}"], [1, 2],
    "Starting best at 0 is wrong for all-negative input (returns 0, not -2). An empty list has no maximum but silently returns 0. Start from v[0] and handle empty input.", "What if every number is below 0?",
    code="int maxOf(const vector<int>& v) {\n    int best = 0;\n    for (int n : v) best = max(best, n);\n    return best;\n}", language="cpp"),

  {"id": "ai-dupes", "type": "ai_review", "skill": "AI code review", "difficulty": 1, "language": "python",
   "prompt": "Three AI assistants wrote has_dupes(nums). Which is fastest for a big list?",
   "solutions": [
     {"label": "A", "code": "def has_dupes(nums):\n    for i in range(len(nums)):\n        for j in range(i + 1, len(nums)):\n            if nums[i] == nums[j]:\n                return True\n    return False"},
     {"label": "B", "code": "def has_dupes(nums):\n    return len(set(nums)) != len(nums)"},
     {"label": "C", "code": "def has_dupes(nums):\n    for n in nums:\n        if nums.count(n) > 1:\n            return True\n    return False"}],
   "choices": ["Solution A", "Solution B", "Solution C"], "answer": 1,
   "explanation": "B builds a set once: O(n). A compares every pair and C calls count() (a full scan) for each item: both O(n²).",
   "hint": "Count the loops, including hidden ones inside built-in functions."},
  {"id": "ai-last", "type": "ai_review", "skill": "AI code review", "difficulty": 1, "language": "python",
   "prompt": "Each should return the last item, or None for an empty list. Which one has a bug?",
   "solutions": [
     {"label": "A", "code": "def last(nums):\n    return nums[-1] if nums else None"},
     {"label": "B", "code": "def last(nums):\n    return nums[len(nums)] if nums else None"},
     {"label": "C", "code": "def last(nums):\n    if not nums:\n        return None\n    return nums[-1]"}],
   "choices": ["Solution A", "Solution B", "Solution C"], "answer": 1,
   "explanation": "Indexes run from 0 to len - 1, so nums[len(nums)] is always out of range (IndexError).", "hint": "What's the last valid index?"},
  {"id": "ai-path", "type": "ai_review", "skill": "AI code review", "difficulty": 2, "language": "python",
   "prompt": "Each serves a file the user names from the uploads folder. Which one is insecure?",
   "solutions": [
     {"label": "A", "code": "def read_upload(name):\n    path = os.path.join(BASE, name)\n    return open(path).read()"},
     {"label": "B", "code": "def read_upload(name):\n    path = os.path.realpath(os.path.join(BASE, name))\n    if not path.startswith(BASE + os.sep):\n        raise PermissionError(name)\n    return open(path).read()"},
     {"label": "C", "code": "def read_upload(name):\n    if name not in ALLOWED_FILES:\n        raise PermissionError(name)\n    return open(os.path.join(BASE, name)).read()"}],
   "choices": ["Solution A", "Solution B", "Solution C"], "answer": 0,
   "explanation": "A allows path traversal: a name like ../../etc/passwd escapes the folder. B checks the resolved path stays inside BASE; C only allows known files.",
   "hint": "What if name contains ../ ?"},
  {"id": "ai-lookup", "type": "ai_review", "skill": "AI code review", "difficulty": 2, "language": "cpp",
   "prompt": "You check whether thousands of values are in v. Which setup makes each check fastest?",
   "solutions": [
     {"label": "A", "code": "bool has(const vector<int>& v, int x) {\n    return find(v.begin(), v.end(), x) != v.end();\n}"},
     {"label": "B", "code": "unordered_set<int> s(v.begin(), v.end());\nbool has(int x) {\n    return s.count(x) > 0;\n}"},
     {"label": "C", "code": "sort(v.begin(), v.end());\nbool has(int x) {\n    return binary_search(v.begin(), v.end(), x);\n}"}],
   "choices": ["Solution A", "Solution B", "Solution C"], "answer": 1,
   "explanation": "B: hash set lookups are O(1) on average. C is O(log n) per check after sorting; A scans the whole vector every time, O(n).",
   "hint": "Compare O(n), O(log n) and O(1) per lookup."},

  Q("ar-photos", "architecture", "System design", "Users upload profile photos. Where should the image files go?", ["Object storage (like S3) behind a CDN, with the database storing just the URL", "Inside the main SQL database as blobs", "On the web server's local disk", "In the users' browser cache"], 0,
    "Object storage scales cheaply and a CDN serves images fast worldwide. Databases are for small structured data; local disks vanish when servers are replaced.", "Big files, read often, from everywhere."),
  Q("ar-email", "architecture", "System design", "Sending a welcome email makes sign-up take 3 seconds. Best fix?", ["Put the email on a message queue and let a background worker send it", "Buy a faster email server", "Send the email before creating the account", "Remove the welcome email"], 0,
    "Queues move slow side effects off the request path: sign-up returns instantly and the worker retries if email fails.", "Does the user need to wait for the email?"),
  Q("ar-cache", "architecture", "System design", "A read-heavy product page hits the database on every view. First improvement?", ["Cache popular data (for example Redis) with an expiry time", "Add more columns to the table", "Switch to a different programming language", "Make users log in first"], 0,
    "Most views ask for the same data. A cache answers repeats from memory and protects the database. Expiry keeps it fresh.", "Same question, asked thousands of times."),
  Q("ar-cdn", "architecture", "System design", "Users worldwide say images and JavaScript load slowly. What helps most?", ["A CDN that serves static files from servers near each user", "A bigger database", "More columns in the user table", "Compress the database backups"], 0,
    "A CDN caches static files at edge locations close to users, cutting distance and load on your servers.", "The problem is distance."),
  Q("ar-consistency", "architecture", "System design", "Which feature needs strong consistency the most?", ["A bank account balance", "The like count on a post", "A video's view counter", "A trending topics list"], 0,
    "Money can't be a little out of date. Likes, views and trends can be eventually consistent.", "Where would a stale value cost real money?"),

  Q("bp-parking", "blueprint", "OOP design", "Parking lot design: pick the 3 classes that belong in the core model.", ["ParkingLot", "ParkingSpot", "Vehicle", "DatabaseConnection", "HttpServer"], [0, 1, 2],
    "The domain is lots, spots and vehicles. Databases and servers are infrastructure, not part of the core model.", "Model the real-world things first."),
  Q("bp-vehicles", "blueprint", "OOP design", "Car, Truck and Motorcycle all have a plate number and a size. Best design?", ["An abstract Vehicle class that Car, Truck and Motorcycle extend", "Three unrelated classes with the fields copied", "One giant class with every field for every vehicle type", "Store vehicles as plain strings"], 0,
    "Shared data and behavior live in the base class; each subclass adds what's different. No copy-paste.", "Shared fields suggest a shared parent."),
  Q("bp-elevator", "blueprint", "OOP design", "Elevator system: who should decide which elevator answers a hall call?", ["An ElevatorController (dispatcher) that assigns requests", "Each Button object", "The Floor class", "Every elevator on its own, with no coordination"], 0,
    "One controller sees all elevators and assigns the best one. Single responsibility: buttons just send requests.", "Someone has to see the whole picture."),
  Q("bp-library", "blueprint", "OOP design", "Library system: a Member borrows a Book. Where does the due date belong?", ["On a Loan object that links the Member and the Book", "On the Book", "On the Member", "On the Library"], 0,
    "A due date belongs to one borrowing, not to the book or member forever. A Loan (association) object holds it.", "The same book is borrowed many times."),
]

# ---------------------------------------------------------------- bosses
bosses = [
  {"id": "boss-lru", "type": "boss", "title": "Build It: LRU Cache", "skill": "Data structures", "difficulty": 2,
   "prompt": "Build a Least Recently Used cache with O(1) get and put, stage by stage.",
   "stages": [
     Q("", "architecture", "Data structures", "Which two data structures give O(1) get and put for an LRU cache?", ["Hash map", "Doubly linked list", "Sorted array", "Binary heap"], [0, 1],
       "The hash map finds a key's node in O(1); the doubly linked list keeps usage order and moves or removes nodes in O(1).", "One for lookup, one for order."),
     Q("", "predict_output", "Data structures", "get(key) finds the key. What must happen to its entry?", ["Move it to the most-recently-used end", "Delete it", "Move it to the least-recently-used end", "Nothing"], 0,
       "Reading counts as a use, so the entry becomes the most recently used.", "Recently USED."),
     Q("", "spot_bug", "Data structures", "This put() evicts the wrong entry. Click the buggy line.", [], 18,
       "popitem(last=True) removes the MOST recently used entry. LRU must evict the oldest: popitem(last=False).", "Which end holds the least recently used item?",
       code="from collections import OrderedDict\n\nclass LRUCache:\n    def __init__(self, capacity):\n        self.cap = capacity\n        self.data = OrderedDict()\n\n    def get(self, key):\n        if key not in self.data:\n            return -1\n        self.data.move_to_end(key)\n        return self.data[key]\n\n    def put(self, key, value):\n        self.data[key] = value\n        self.data.move_to_end(key)\n        if len(self.data) > self.cap:\n            self.data.popitem(last=True)"),
     Q("", "big_o", "Data structures", "With the fix, what's the time for get and put?", ["O(1)", "O(log n)", "O(n)", "O(n log n)"], 0,
       "Hash lookup plus linked-list moves are all constant time.", "That was the whole point of the design."),
   ]},
  {"id": "boss-scale", "type": "boss", "title": "Scale It: URL Shortener", "skill": "System design", "difficulty": 2,
   "prompt": "Grow a URL shortener from one server to millions of users.",
   "stages": [
     Q("", "architecture", "System design", "Reads outnumber writes 100 to 1. What helps most first?", ["A cache in front of the database", "A bigger CPU on the one server", "Store URLs in a text file", "Rewrite it in assembly"], 0,
       "Most traffic is the same popular links being read. Caching them takes almost all the load off the database.", "Reads dominate."),
     Q("", "architecture", "System design", "Traffic grows 10×. The single app server is maxed out.", ["Add more app servers behind a load balancer", "Increase the database disk size", "Make the short links shorter", "Turn off logging"], 0,
       "Stateless app servers scale horizontally; the load balancer spreads requests across them.", "Scale out, not up."),
     Q("", "architecture", "System design", "The database is now a single point of failure. Fix it.", ["Add a replica with automatic failover", "Add a second cache", "Restart it every night", "Move it onto the app server"], 0,
       "A replica keeps a live copy; failover promotes it if the primary dies.", "What survives if one machine dies?"),
     Q("", "architecture", "System design", "Many servers now create short codes. How do you keep codes unique?", ["Give each server its own ID range (or use a central counter) and encode IDs in base62", "Random 2-letter codes", "Use the full long URL as the code", "Each server counts from 1"], 0,
       "Non-overlapping ID ranges can't collide, and base62 keeps codes short. 2-letter random codes run out and collide fast.", "Avoid two servers picking the same number."),
   ]},
  {"id": "boss-mock", "type": "boss", "title": "Mock Interview", "skill": "Interview", "difficulty": 3,
   "prompt": "The full loop: clarify, code, complexity, a twist, and a behavioral question.",
   "stages": [
     {**[c for c in code if c["id"] == "code-move-zeros"][0], "id": "mock-code"},
     Q("", "big_o", "Interview", "Twist: \"Now do it in place with O(1) extra space.\" Which approach works?", ["Two pointers: write each non-zero forward, then fill the rest with zeros", "Sort the list in descending order", "Copy non-zeros into a new list", "Store positions in a hash map"], 0,
       "The write-pointer approach overwrites the same list and only uses one index variable. Sorting breaks the original order; new lists and maps use O(n) space.", "No new list allowed."),
     Q("", "story", "Interview", "\"Tell me about a time you had to learn something quickly.\" Which answer is strongest?", [
       "I'm a fast learner, so it's never a problem.",
       "Our team switched to Docker two weeks before a release. I took the setup task, followed the official tutorial, containerized one small service first, wrote a short guide for the team, and we shipped on time with every service running in containers.",
       "I watched a lot of videos and eventually got it.",
       "My teammate learned it and showed me."], 1,
       "Concrete situation, clear actions (small first step, documented it for others) and a result.", "STAR again."),
   ]},
]

os.makedirs(OUT, exist_ok=True)
def dump(name, data):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
dump("code_rooms.json", code)
dump("quick_rooms.json", quick)
dump("interview_rooms.json", heavy)
dump("bosses.json", bosses)
print(len(code), len(quick), len(heavy), len(bosses))

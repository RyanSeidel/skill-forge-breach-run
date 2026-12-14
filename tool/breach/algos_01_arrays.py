"""Arrays, hashing, two pointers."""
from algo_lib import add

add(id="contains-duplicate", title="Contains Duplicate", skill="Hashing", d=1,
    brief="Check a list for repeated numbers.",
    prompt="Return true if any number appears at least twice in the list, false if every number is distinct.\nInput: a list of integers (possibly empty).",
    ask=["Can the list be empty?", "Do you want true/false, or the repeated value itself?",
         "Should I use a set, or sort the list first?", "Can I print the duplicates as I find them?"],
    why="Set or sort is your call, not the interviewer's, and extra printing breaks the expected output. Empty input and the exact return value change your code.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="A set remembers what you've seen and checks in O(1) on average, so one pass is O(n) time and O(n) space. Sorting first also works in O(n log n).",
    hint="Keep a set of numbers you've already seen.",
    steps="Make an empty set.\nFor each number: if it's already in the set, return true; otherwise add it.\nReturn false.",
    py='''
def contains_duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False
''',
    cpp='''
bool containsDuplicate(const vector<int>& nums) {
    unordered_set<int> seen;
    for (int n : nums) {
        if (seen.count(n)) return true;
        seen.insert(n);
    }
    return false;
}
''',
    pyd="print(_out(contains_duplicate(_ints(0))))",
    cppd='auto nums = _ints(0);\ncout << _out(containsDuplicate(nums)) << "\\n";',
    tests=["1 2 3 1", "1 2 3 4", ""],
    hidden=["5", "-1 -1", "1 5 -2 -4 0 7 9 0"])

add(id="group-anagrams", title="Group Anagrams", skill="Hashing", d=2,
    brief="Group words that are anagrams of each other.",
    prompt="Put the words into groups where every word in a group uses exactly the same letters. Keep repeated words. Return the groups in any order.\nInput: lowercase words on one line. Output (sorted for you): one group per line.",
    ask=["Are the words only lowercase letters?", "If the same word appears twice, do both copies stay?",
         "Should I store the groups in a dictionary or a list?", "Can I print each group as soon as I find it?"],
    why="How you store the groups is your decision, and printing early breaks the output. Letters-only input decides your key, and duplicates decide what you keep.",
    cx="O(n)|*O(n·k log k)|O(n²·k)|O(2ⁿ)",
    expl="For n words of length up to k, sorting each word costs k log k and the dictionary work is O(1) per word: O(n·k log k). Counting letters instead of sorting gives O(n·k).",
    hint="Two words are anagrams when their sorted letters match. Use that as a dictionary key.",
    steps="Make a dictionary from key to list of words.\nFor each word: key = its letters, sorted.\nAppend the word to groups[key].\nReturn all the lists.",
    py='''
def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups[''.join(sorted(w))].append(w)
    return list(groups.values())
''',
    cpp='''
vector<vector<string>> groupAnagrams(const vector<string>& words) {
    unordered_map<string, vector<string>> groups;
    for (const string& w : words) {
        string key = w;
        sort(key.begin(), key.end());
        groups[key].push_back(w);
    }
    vector<vector<string>> out;
    for (auto& g : groups) out.push_back(g.second);
    return out;
}
''',
    pyd="print(_out(_sortall(group_anagrams(_words(0)))))",
    cppd='auto words = _words(0);\ncout << _out(_sortall(groupAnagrams(words))) << "\\n";',
    tests=["eat tea tan ate nat bat", "a", "abc bca cab xyz zyx"],
    hidden=["", "ab ba ab", "listen silent enlist google gogole"])

add(id="longest-consecutive", title="Longest Consecutive Sequence", skill="Hashing", d=2,
    brief="Find the longest run of consecutive numbers in a list.",
    prompt="Return the length of the longest run of consecutive integers (like 4, 5, 6, 7) you can make from the list's values. The numbers don't have to sit next to each other in the list, and a repeated value only counts once. Aim for O(n).\nInput: a list of integers (possibly empty).",
    ask=["Do the numbers have to be next to each other in the list?", "How should repeated numbers count?",
         "Is it okay if I use a hash set?", "Will the numbers all be positive?"],
    why="Using a set is your choice, and negative numbers work the same way. Whether the run must be adjacent, and how repeats count, change the answer itself.",
    cx="O(log n)|*O(n)|O(n log n)|O(n²)",
    expl="Put everything in a set. Only start counting from numbers whose n − 1 is missing, so each number is visited at most twice: O(n). Sorting first gives O(n log n).",
    hint="Only start counting from a number whose n − 1 is missing: that's the start of a run.",
    steps="Put all numbers in a set.\nFor each n in the set: if n − 1 is not in the set, count n, n+1, n+2… while they're in the set.\nKeep the longest count.",
    py='''
def longest_consecutive(nums):
    s = set(nums)
    best = 0
    for n in s:
        if n - 1 not in s:
            length = 1
            while n + length in s:
                length += 1
            best = max(best, length)
    return best
''',
    cpp='''
int longestConsecutive(const vector<int>& nums) {
    unordered_set<int> s(nums.begin(), nums.end());
    int best = 0;
    for (int n : s) {
        if (!s.count(n - 1)) {
            int length = 1;
            while (s.count(n + length)) length++;
            best = max(best, length);
        }
    }
    return best;
}
''',
    pyd="print(_out(longest_consecutive(_ints(0))))",
    cppd='auto nums = _ints(0);\ncout << _out(longestConsecutive(nums)) << "\\n";',
    tests=["100 4 200 1 3 2", "0 3 7 2 5 8 4 6 0 1", ""],
    hidden=["1 2 0 1", "9", "-3 -2 -1 5 6"])

add(id="two-sum-sorted", title="Two Sum II (Sorted)", skill="Two pointers", d=2,
    brief="Find two numbers in a list that add up to a target, without using extra memory.",
    prompt="The list is sorted ascending and has exactly one pair that adds up to target. Return the two positions counted from 1 (not 0), smaller first. Use only O(1) extra space.\nInput: line 1 the list, line 2 the target.",
    ask=["Is the list sorted?", "Should the positions start at 0 or at 1?",
         "Can I use a hash map?", "Can the target be negative?"],
    why="The brief already rules out extra memory, so a hash map is out, and a negative target changes nothing. Sorted order makes two pointers possible, and 1-based positions change what you return.",
    cx="O(1)|O(log n)|*O(n)|O(n log n)",
    expl="One pointer at each end. If the sum is too small, move the left one up; too big, move the right one down. Each step rules out one number: O(n) time, O(1) space.",
    hint="Start with one pointer at each end. If the sum is too small, which pointer should move?",
    steps="l = 0, r = last.\nWhile l < r: s = nums[l] + nums[r].\nIf s == target, return [l + 1, r + 1].\nIf s < target move l right, else move r left.",
    py='''
def two_sum_sorted(nums, target):
    l, r = 0, len(nums) - 1
    while l < r:
        s = nums[l] + nums[r]
        if s == target:
            return [l + 1, r + 1]
        if s < target:
            l += 1
        else:
            r -= 1
    return []
''',
    cpp='''
vector<int> twoSumSorted(const vector<int>& nums, int target) {
    int l = 0, r = (int)nums.size() - 1;
    while (l < r) {
        int s = nums[l] + nums[r];
        if (s == target) return {l + 1, r + 1};
        if (s < target) l++;
        else r--;
    }
    return {};
}
''',
    pyd="print(_out(two_sum_sorted(_ints(0), _int(1))))",
    cppd='auto nums = _ints(0);\nint target = _int(1);\ncout << _out(twoSumSorted(nums, target)) << "\\n";',
    tests=["2 7 11 15\n9", "2 3 4\n6", "-1 0\n-1"],
    hidden=["1 2 3 4 4 9 56 90\n8", "-5 -3 0 2 9\n-8", "1 3 5 7 9 11\n20"])

add(id="three-sum", title="3Sum", skill="Two pointers", d=2,
    brief="Find every trio of numbers in a list that adds up to zero.",
    prompt="Return every triple [a, b, c] from the list with a + b + c = 0. Each triple uses three different positions, and your answer must not list the same triple twice.\nInput: a list of integers. Output (sorted for you): one triple per line, or empty.",
    ask=["Can the same triple appear twice in my answer?", "Can one position be used more than once in a triple?",
         "Should I sort the list in place or make a copy?", "Is it okay to use nested loops?"],
    why="Copying and loop style are your decisions. Duplicate triples and reusing a position decide whether you skip repeats and where the pointers start.",
    cx="O(n)|O(n log n)|*O(n²)|O(n³)",
    expl="Sort, then for each first number run two pointers over the rest: n × n = O(n²). Skipping equal neighbours keeps triples unique. Three nested loops would be O(n³).",
    hint="Sort first. Fix one number, then look for a pair summing to its negative with two pointers.",
    steps="Sort the list.\nFor each i (skip it if it equals the previous number): l = i + 1, r = end.\nWhile l < r: if the sum is 0 record it, move l past repeats and move r; if too small l++, else r--.",
    py='''
def three_sum(nums):
    nums = sorted(nums)
    res = []
    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s == 0:
                res.append([nums[i], nums[l], nums[r]])
                l += 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
                r -= 1
            elif s < 0:
                l += 1
            else:
                r -= 1
    return res
''',
    cpp='''
vector<vector<int>> threeSum(vector<int> nums) {
    sort(nums.begin(), nums.end());
    vector<vector<int>> res;
    int n = (int)nums.size();
    for (int i = 0; i < n; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;
        int l = i + 1, r = n - 1;
        while (l < r) {
            int s = nums[i] + nums[l] + nums[r];
            if (s == 0) {
                res.push_back({nums[i], nums[l], nums[r]});
                l++;
                while (l < r && nums[l] == nums[l - 1]) l++;
                r--;
            } else if (s < 0) {
                l++;
            } else {
                r--;
            }
        }
    }
    return res;
}
''',
    pyd="print(_out(_sortall(three_sum(_ints(0)))))",
    cppd='auto nums = _ints(0);\ncout << _out(_sortall(threeSum(nums))) << "\\n";',
    tests=["-1 0 1 2 -1 -4", "0 1 1", "0 0 0"],
    hidden=["0 0 0 0", "-2 0 1 1 2", "3 -2 1 0", "-4 -1 -1 0 1 2"])

add(id="container-water", title="Container With Most Water", skill="Two pointers", d=2,
    brief="Pick the two walls that hold the most water.",
    prompt="heights[i] is a vertical wall at position i. Two walls hold water up to the shorter wall's height, across the distance between them. Walls in between don't get in the way. Return the most water any pair can hold.\nInput: at least 2 non-negative heights.",
    ask=["Do the walls between my two walls block the water?", "Is the amount the distance times the shorter wall?",
         "Can I sort the heights first?", "Should I round the answer?"],
    why="Sorting would lose the positions, which the answer depends on, and the answer is a whole number. Whether middle walls block water and how the amount is measured define the problem.",
    cx="O(log n)|*O(n)|O(n log n)|O(n²)",
    expl="Two pointers from the ends. The shorter wall limits the water, so move it inward: keeping it can only lose width. O(n) instead of checking all O(n²) pairs.",
    hint="Start with the widest pair. Which wall should move inward, and why?",
    steps="l = 0, r = last, best = 0.\nWhile l < r: best = max(best, (r − l) × min(h[l], h[r])).\nMove the pointer at the shorter wall inward.\nReturn best.",
    py='''
def max_area(heights):
    l, r = 0, len(heights) - 1
    best = 0
    while l < r:
        best = max(best, (r - l) * min(heights[l], heights[r]))
        if heights[l] < heights[r]:
            l += 1
        else:
            r -= 1
    return best
''',
    cpp='''
int maxArea(const vector<int>& heights) {
    int l = 0, r = (int)heights.size() - 1, best = 0;
    while (l < r) {
        best = max(best, (r - l) * min(heights[l], heights[r]));
        if (heights[l] < heights[r]) l++;
        else r--;
    }
    return best;
}
''',
    pyd="print(_out(max_area(_ints(0))))",
    cppd='auto heights = _ints(0);\ncout << _out(maxArea(heights)) << "\\n";',
    tests=["1 8 6 2 5 4 8 3 7", "1 1", "4 3 2 1 4"],
    hidden=["1 2 1", "0 0", "2 3 10 5 7 8 9", "1 2 4 3"])

add(id="trapping-rain", title="Trapping Rain Water", skill="Two pointers", d=3,
    brief="Work out how much rain gets trapped between bars.",
    prompt="heights[i] is a bar of width 1. After rain, water fills every dip that has a taller bar on both sides; water spills off both ends. Return the total units of water trapped.\nInput: a list of non-negative heights (possibly empty).",
    ask=["Does water spill off the two ends?", "Are all the bars the same width?",
         "Can I change the heights list?", "Is it fine to use extra arrays?"],
    why="Editing the input or using extra arrays is your call. Whether water escapes at the ends and how wide each bar is decide how much each spot holds.",
    cx="O(log n)|*O(n)|O(n log n)|O(n²)",
    expl="Water above bar i is min(tallest on its left, tallest on its right) − height[i]. Two pointers keep both maxima in one pass: O(n) time, O(1) space.",
    hint="The water over a spot depends on the tallest bar to its left and the tallest to its right.",
    steps="l = 0, r = last, leftMax = rightMax = 0.\nWork on the side with the lower bar.\nIf that bar is below its side's max, add the difference; otherwise update the max.\nMove that pointer inward.",
    py='''
def trap(heights):
    l, r = 0, len(heights) - 1
    left_max = right_max = water = 0
    while l < r:
        if heights[l] < heights[r]:
            left_max = max(left_max, heights[l])
            water += left_max - heights[l]
            l += 1
        else:
            right_max = max(right_max, heights[r])
            water += right_max - heights[r]
            r -= 1
    return water
''',
    cpp='''
int trap(const vector<int>& heights) {
    int l = 0, r = (int)heights.size() - 1;
    int leftMax = 0, rightMax = 0, water = 0;
    while (l < r) {
        if (heights[l] < heights[r]) {
            leftMax = max(leftMax, heights[l]);
            water += leftMax - heights[l];
            l++;
        } else {
            rightMax = max(rightMax, heights[r]);
            water += rightMax - heights[r];
            r--;
        }
    }
    return water;
}
''',
    pyd="print(_out(trap(_ints(0))))",
    cppd='auto heights = _ints(0);\ncout << _out(trap(heights)) << "\\n";',
    tests=["0 1 0 2 1 0 1 3 2 1 2 1", "4 2 0 3 2 5", "1 2 3"],
    hidden=["", "5 0 5", "3 0 0 2 0 4", "2 1 2 1 2"])

add(id="stock-once", title="Best Time to Buy and Sell Stock", skill="Arrays", d=1,
    brief="Make the most money buying and selling a stock once.",
    prompt="prices[i] is the stock's price on day i. Buy on one day and sell on a later day. Return the best profit, or 0 if every trade would lose money.\nInput: a list of prices (at least 1).",
    ask=["Do I have to sell on a later day than I buy?", "What should I return if every trade loses money?",
         "Should I keep track of which days I picked?", "Can I print the days I picked?"],
    why="Tracking the days is a design choice, and printing breaks the answer. The sell-after-buy rule and the no-profit case decide the logic and the return value.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Walk the days once, remembering the lowest price so far. The best profit is the biggest gap between today's price and that low. O(n) time, O(1) space.",
    hint="Remember the cheapest price you've seen so far.",
    steps="low = infinity, best = 0.\nFor each price: low = min(low, price); best = max(best, price − low).\nReturn best.",
    py='''
def max_profit(prices):
    low = float('inf')
    best = 0
    for p in prices:
        low = min(low, p)
        best = max(best, p - low)
    return best
''',
    cpp='''
int maxProfit(const vector<int>& prices) {
    int low = INT_MAX, best = 0;
    for (int p : prices) {
        low = min(low, p);
        best = max(best, p - low);
    }
    return best;
}
''',
    pyd="print(_out(max_profit(_ints(0))))",
    cppd='auto prices = _ints(0);\ncout << _out(maxProfit(prices)) << "\\n";',
    tests=["7 1 5 3 6 4", "7 6 4 3 1", "2 4 1"],
    hidden=["5", "1 2", "3 3 5 0 0 3 1 4", "2 1 2 1 0 1 2"])

add(id="single-number", title="Single Number", skill="Bit manipulation", d=1,
    brief="Find the number that appears only once.",
    prompt="Every number in the list appears exactly twice except one, which appears once. Return that one, using O(1) extra space.\nInput: a non-empty list of integers.",
    ask=["Does every other number appear exactly twice?", "Can I use extra memory like a set?",
         "Will the list be very long?", "Can the single number be negative?"],
    why="Length and sign don't change the trick. 'Exactly twice' is what makes XOR work, and the memory limit rules out a set.",
    cx="O(1)|O(log n)|*O(n)|O(n log n)",
    expl="x ^ x = 0 and x ^ 0 = x, so XOR-ing everything cancels every pair and leaves the single number. O(n) time, O(1) space.",
    hint="What is x XOR x? What is x XOR 0?",
    steps="result = 0.\nFor each number: result ^= number.\nReturn result.",
    py='''
def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result
''',
    cpp='''
int singleNumber(const vector<int>& nums) {
    int result = 0;
    for (int n : nums) result ^= n;
    return result;
}
''',
    pyd="print(_out(single_number(_ints(0))))",
    cppd='auto nums = _ints(0);\ncout << _out(singleNumber(nums)) << "\\n";',
    tests=["2 2 1", "4 1 2 1 2", "1"],
    hidden=["-1 5 5", "7 3 7 9 3", "0 10 10"])

add(id="plus-one", title="Plus One", skill="Arrays", d=1,
    brief="Add one to a number stored as a list of digits.",
    prompt="digits holds a non-negative number, most significant digit first, with no leading zeros (except the number 0). Add one and return the new digits. The number can be far too big for an integer.\nInput: a list of digits.",
    ask=["Which end holds the most significant digit?", "Could the number be too big to fit in an int?",
         "Is it fine to return a new list instead of changing this one?", "Should I check every digit is 0–9?"],
    why="Returning a new list is your choice, and the digits are always valid. Digit order and huge numbers decide how you carry.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Walk from the last digit: a 9 becomes 0 and carries; anything else goes up by one and you stop. If every digit was 9, put a 1 in front. O(n) worst case.",
    hint="Start at the last digit. What happens to a 9?",
    steps="For i from the last digit to the first: if digits[i] < 9, add one and return.\nOtherwise set it to 0 and keep going.\nIf you get past the front, put a 1 in front.",
    py='''
def plus_one(digits):
    digits = digits[:]
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits
''',
    cpp='''
vector<int> plusOne(vector<int> digits) {
    for (int i = (int)digits.size() - 1; i >= 0; i--) {
        if (digits[i] < 9) {
            digits[i]++;
            return digits;
        }
        digits[i] = 0;
    }
    digits.insert(digits.begin(), 1);
    return digits;
}
''',
    pyd="print(_out(plus_one(_ints(0))))",
    cppd='auto digits = _ints(0);\ncout << _out(plusOne(digits)) << "\\n";',
    tests=["1 2 3", "4 3 2 1", "9"],
    hidden=["9 9 9", "0", "1 9 9", "9 8 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9"])

add(id="valid-sudoku", title="Valid Sudoku", skill="Hashing", d=2,
    brief="Check whether a partly filled Sudoku board breaks any rules.",
    prompt="The board is 9 rows of 9 characters: digits 1–9, or '.' for an empty cell. Return true if no row, column or 3×3 box contains the same digit twice. The board does not need to be solvable.\nInput: 9 lines of 9 characters.",
    ask=["Does the board have to be solvable, or just follow the rules so far?", "How are empty cells shown?",
         "Should I solve the board as well?", "Is the board always 9 by 9?"],
    why="Solving isn't asked for, and a Sudoku board is always 9 by 9. Solvability changes what 'valid' means, and the empty marker tells you what to skip.",
    cx="*O(1)|O(n)|O(n²)|O(n³)",
    expl="Each of the 81 cells is checked once against three sets. A fixed-size board is constant work; for an n×n board it would be O(n²).",
    hint="Keep a set for each row, each column and each box. Box number = (row // 3) * 3 + col // 3.",
    steps="Make 9 row sets, 9 column sets and 9 box sets.\nFor each filled cell: if its digit is already in its row, column or box set, return false.\nOtherwise add it to all three.\nReturn true.",
    py='''
def is_valid_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for r in range(9):
        for c in range(9):
            v = board[r][c]
            if v == '.':
                continue
            b = (r // 3) * 3 + c // 3
            if v in rows[r] or v in cols[c] or v in boxes[b]:
                return False
            rows[r].add(v)
            cols[c].add(v)
            boxes[b].add(v)
    return True
''',
    cpp='''
bool isValidSudoku(const vector<vector<char>>& board) {
    bool rows[9][9] = {}, cols[9][9] = {}, boxes[9][9] = {};
    for (int r = 0; r < 9; r++) {
        for (int c = 0; c < 9; c++) {
            char v = board[r][c];
            if (v == '.') continue;
            int d = v - '1', b = (r / 3) * 3 + c / 3;
            if (rows[r][d] || cols[c][d] || boxes[b][d]) return false;
            rows[r][d] = cols[c][d] = boxes[b][d] = true;
        }
    }
    return true;
}
''',
    pyd="print(_out(is_valid_sudoku(_cgrid(0))))",
    cppd='auto board = _cgrid(0);\ncout << _out(isValidSudoku(board)) << "\\n";',
    tests=["53..7....\n6..195...\n.98....6.\n8...6...3\n4..8.3..1\n7...2...6\n.6....28.\n...419..5\n....8..79",
           "83..7....\n6..195...\n.98....6.\n8...6...3\n4..8.3..1\n7...2...6\n.6....28.\n...419..5\n....8..79",
           ".........\n.........\n.........\n.........\n.........\n.........\n.........\n.........\n........."],
    hidden=["1........\n.1.......\n.........\n.........\n.........\n.........\n.........\n.........\n.........",
            "123456789\n456789123\n789123456\n214365897\n365897214\n897214365\n531642978\n642978531\n978531642",
            "5.......5\n.........\n.........\n.........\n.........\n.........\n.........\n.........\n........."])

add(id="multiply-strings", title="Multiply Strings", skill="Math", d=2,
    brief="Multiply two numbers that are given as text.",
    prompt="num1 and num2 are non-negative whole numbers written as strings, possibly hundreds of digits long. Return their product as a string, with no leading zeros. Don't convert the whole strings to integers.\nInput: line 1 num1, line 2 num2.",
    ask=["Can the numbers be too long for a normal integer?", "Am I allowed to turn the strings straight into ints?",
         "Should I write a helper for adding strings?", "Can I format the answer with commas?"],
    why="Helpers are your call, and commas would change the expected output. The size of the numbers and the no-conversion rule are what make this a long-multiplication problem.",
    cx="O(n + m)|*O(n·m)|O(n²·m²)|O(2ⁿ)",
    expl="Grade-school multiplication: every digit of one number times every digit of the other, added into the right place. O(n·m) for lengths n and m.",
    hint="Digit i of num1 times digit j of num2 lands at position i + j + 1 of a result array of length n + m.",
    steps="res = n + m zeros.\nFor i from the end of num1, j from the end of num2: add the digit product to res[i + j + 1] and carry into res[i + j].\nJoin the digits, strip leading zeros, and return \"0\" if nothing is left.",
    py='''
def multiply(num1, num2):
    res = [0] * (len(num1) + len(num2))
    for i in range(len(num1) - 1, -1, -1):
        for j in range(len(num2) - 1, -1, -1):
            p = int(num1[i]) * int(num2[j]) + res[i + j + 1]
            res[i + j + 1] = p % 10
            res[i + j] += p // 10
    s = ''.join(map(str, res)).lstrip('0')
    return s or '0'
''',
    cpp='''
string multiply(const string& num1, const string& num2) {
    vector<int> res(num1.size() + num2.size(), 0);
    for (int i = (int)num1.size() - 1; i >= 0; i--) {
        for (int j = (int)num2.size() - 1; j >= 0; j--) {
            int p = (num1[i] - '0') * (num2[j] - '0') + res[i + j + 1];
            res[i + j + 1] = p % 10;
            res[i + j] += p / 10;
        }
    }
    string s;
    for (int d : res) {
        if (s.empty() && d == 0) continue;
        s += char('0' + d);
    }
    return s.empty() ? "0" : s;
}
''',
    pyd="print(_out(multiply(_words(0)[0], _words(1)[0])))",
    cppd='string a = _words(0)[0], b = _words(1)[0];\ncout << _out(multiply(a, b)) << "\\n";',
    tests=["2\n3", "123\n456", "0\n52"],
    hidden=["999\n999", "123456789\n987654321", "1\n0", "12345678901234567890\n98765432109876543210"])

add(id="reverse-integer", title="Reverse Integer", skill="Math", d=2,
    brief="Reverse the digits of a number.",
    prompt="Return x with its digits reversed, keeping the sign (-123 becomes -321). If the result doesn't fit in a signed 32-bit integer (−2³¹ to 2³¹ − 1), return 0. Pretend 64-bit integers don't exist.\nInput: one integer.",
    ask=["What should happen if the reversed number overflows?", "What happens to a minus sign?",
         "Can I turn it into a string and back?", "Should I print each digit as I go?"],
    why="Using a string is an approach choice, and printing breaks the output. Overflow and the sign are the two rules that change the answer.",
    cx="O(1)|*O(log x)|O(x)|O(x²)",
    expl="Pop the last digit (x % 10) and push it onto the result (res × 10 + digit). There are about log₁₀|x| digits, so O(log x). Check for overflow before each push.",
    hint="In Python, -123 % 10 is 7, not -3. Work with the absolute value and put the sign back at the end.",
    steps="sign = −1 if x < 0 else 1; x = |x|.\nWhile x > 0: res = res × 10 + x % 10; x //= 10.\nres *= sign.\nIf res is outside the 32-bit range return 0, else res.",
    py='''
def reverse_int(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    res = 0
    while x:
        res = res * 10 + x % 10
        x //= 10
    res *= sign
    if res < -2**31 or res > 2**31 - 1:
        return 0
    return res
''',
    cpp='''
int reverseInt(int x) {
    int res = 0;
    while (x != 0) {
        int d = x % 10;
        x /= 10;
        if (res > INT_MAX / 10 || (res == INT_MAX / 10 && d > 7)) return 0;
        if (res < INT_MIN / 10 || (res == INT_MIN / 10 && d < -8)) return 0;
        res = res * 10 + d;
    }
    return res;
}
''',
    pyd="print(_out(reverse_int(_int(0))))",
    cppd='int x = _int(0);\ncout << _out(reverseInt(x)) << "\\n";',
    tests=["123", "-123", "120"],
    hidden=["0", "1534236469", "-2147483648", "1463847412"])

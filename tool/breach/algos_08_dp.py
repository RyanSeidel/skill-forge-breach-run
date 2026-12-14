"""1-D and 2-D dynamic programming."""
from algo_lib import add

# ---------------------------------------------------------------- 1-D

add(id="climbing-stairs", title="Climbing Stairs", skill="Dynamic programming", d=1,
    brief="Count the ways to climb a staircase.",
    prompt="A staircase has n steps. Each move climbs 1 or 2 steps. Return how many different sequences of moves reach the top exactly.\nInput: n (1 ≤ n ≤ 45).",
    ask=["Can each move be only 1 or 2 steps?", "Do 1+2 and 2+1 count as different ways?",
         "Can I start partway up?", "Should I list the ways or just count them?"],
    why="You always start at the bottom, and only the count is asked. The allowed step sizes and whether order matters are what set the recurrence.",
    cx="O(1)|*O(n)|O(n²)|O(2ⁿ)",
    expl="ways(n) = ways(n − 1) + ways(n − 2), the Fibonacci recurrence. Two rolling variables give one pass: O(n) time, O(1) space.",
    hint="To reach step n, your last move came from step n − 1 or step n − 2.",
    steps="a, b = 1, 1 (ways to reach steps 0 and 1).\nRepeat n − 1 times: a, b = b, a + b.\nReturn b.",
    py='''
def climb_stairs(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b
''',
    cpp='''
int climbStairs(int n) {
    int a = 1, b = 1;
    for (int i = 1; i < n; i++) {
        int c = a + b;
        a = b;
        b = c;
    }
    return b;
}
''',
    pyd="print(_out(climb_stairs(_int(0))))",
    cppd='cout << _out(climbStairs(_int(0))) << "\\n";',
    tests=["2", "3", "1"],
    hidden=["5", "10", "45"])

add(id="house-robber", title="House Robber", skill="Dynamic programming", d=2,
    brief="Take as much as you can from a row of houses.",
    prompt="Each number is the money in a house along a street. You can't take from two houses next to each other. Return the most money you can take.\nInput: the amounts (all ≥ 0).",
    ask=["Is it only houses directly next to each other that I can't both take?", "Can the amounts be zero?",
         "Can I skip as many houses in a row as I like?", "Should I return which houses I took?"],
    why="Skipping is always allowed, and only the total is asked for. The adjacency rule is the whole constraint, and zero values are an edge case.",
    cx="O(1)|*O(n)|O(n²)|O(2ⁿ)",
    expl="best(i) = max(best(i − 1), best(i − 2) + nums[i]). Two rolling variables: O(n) time, O(1) space.",
    hint="At each house: either skip it (keep the best so far) or take it (its money + the best from two houses back).",
    steps="prev2, prev1 = 0, 0.\nFor each amount x: prev2, prev1 = prev1, max(prev1, prev2 + x).\nReturn prev1.",
    py='''
def rob(nums):
    prev2, prev1 = 0, 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1
''',
    cpp='''
int rob(const vector<int>& nums) {
    int prev2 = 0, prev1 = 0;
    for (int x : nums) {
        int cur = max(prev1, prev2 + x);
        prev2 = prev1;
        prev1 = cur;
    }
    return prev1;
}
''',
    pyd="print(_out(rob(_ints(0))))",
    cppd='cout << _out(rob(_ints(0))) << "\\n";',
    tests=["1 2 3 1", "2 7 9 3 1", "5"],
    hidden=["2 1 1 2", "0 0 0", "10 1 1 10 1 1 10", "4 1 2 7 5 3 1"])

add(id="house-robber-ii", title="House Robber II", skill="Dynamic programming", d=2,
    brief="Take as much as you can from houses arranged in a circle.",
    prompt="Same as House Robber, but the houses stand in a circle: the first and last houses are neighbours. You can't take from two neighbouring houses. Return the most money you can take.\nInput: the amounts (all ≥ 0).",
    ask=["Are the first and last houses neighbours?", "What if there's only one house?",
         "Can I start robbing from any house?", "Can the amounts be negative?"],
    why="Where you start changes nothing in a circle, and amounts are never negative. The circle link is what makes this harder, and with one house you can't drop either end.",
    cx="O(1)|*O(n)|O(n²)|O(2ⁿ)",
    expl="You can't take both the first and last house, so run the straight-line robber twice, once without the first house and once without the last, and take the better result: O(n).",
    hint="You can't take both the first and last house. Try the street without the first, then without the last.",
    steps="If there's one house, return its value.\nReturn max(rob_line(nums[1:]), rob_line(nums[:-1])), where rob_line is the House Robber answer.",
    py='''
def rob_circle(nums):
    if len(nums) == 1:
        return nums[0]

    def line(houses):
        prev2, prev1 = 0, 0
        for x in houses:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1

    return max(line(nums[1:]), line(nums[:-1]))
''',
    cpp='''
int robLine(const vector<int>& nums, size_t from, size_t to) {
    int prev2 = 0, prev1 = 0;
    for (size_t i = from; i < to; i++) {
        int cur = max(prev1, prev2 + nums[i]);
        prev2 = prev1;
        prev1 = cur;
    }
    return prev1;
}

int robCircle(const vector<int>& nums) {
    if (nums.size() == 1) return nums[0];
    return max(robLine(nums, 1, nums.size()), robLine(nums, 0, nums.size() - 1));
}
''',
    pyd="print(_out(rob_circle(_ints(0))))",
    cppd='cout << _out(robCircle(_ints(0))) << "\\n";',
    tests=["2 3 2", "1 2 3 1", "7"],
    hidden=["1 2 3", "5 1 1 5", "200 3 140 20 10", "4 1 2 7 5 3 1"])

add(id="coin-change-ii", title="Coin Change II", skill="Dynamic programming", d=2,
    brief="Count the ways to make an amount from coins.",
    prompt="Return the number of combinations of coins that add up to amount. You have unlimited coins of each value, and the values are distinct. Different orders of the same coins count once.\nInput: line 1 amount, line 2 the coin values.",
    ask=["Do 1+2 and 2+1 count as one way?", "If the amount is 0, is there one way (no coins) or none?",
         "Should I return the fewest coins needed?", "Will the coins be sorted?"],
    why="The fewest-coins version is a different problem, and sorting doesn't matter for this DP. Order is the trap (counting orders gives a bigger number), and amount 0 sets the base case.",
    cx="O(n)|O(n + a)|*O(n·a)|O(aⁿ)",
    expl="ways[x] counts the combinations that make x. Loop coins on the outside so each combination is counted in one order only. n coins × amount a: O(n·a).",
    hint="Put the coin loop on the outside. Then each coin is only ever added after the coins before it, so each combination is counted once.",
    steps="ways = [1] + [0] * amount.\nFor each coin: for x from coin to amount: ways[x] += ways[x − coin].\nReturn ways[amount].",
    py='''
def change(amount, coins):
    ways = [1] + [0] * amount
    for coin in coins:
        for x in range(coin, amount + 1):
            ways[x] += ways[x - coin]
    return ways[amount]
''',
    cpp='''
long long change(int amount, const vector<int>& coins) {
    vector<long long> ways(amount + 1, 0);
    ways[0] = 1;
    for (int coin : coins)
        for (int x = coin; x <= amount; x++) ways[x] += ways[x - coin];
    return ways[amount];
}
''',
    pyd="print(_out(change(_int(0), _ints(1))))",
    cppd='cout << _out(change(_int(0), _ints(1))) << "\\n";',
    tests=["5\n1 2 5", "3\n2", "0\n7"],
    hidden=["10\n10", "11\n1 5 10", "100\n1 5 10 25", "7\n2 4"])

add(id="decode-ways", title="Decode Ways", skill="Dynamic programming", d=2,
    brief="Count the ways a string of digits could be decoded into letters.",
    prompt="Letters are encoded as numbers: A = 1, B = 2, … Z = 26. Return how many ways the digit string could be decoded. A part can't start with 0, so \"06\" is not a valid code for F.\nInput: the digits.",
    ask=["Is a part with a leading zero, like \"06\", invalid?", "What should I return if the string can't be decoded at all?",
         "Should I return the decoded words?", "Can the string be very long?"],
    why="Only the count is asked, and length just affects speed. Leading zeros and impossible strings are where most wrong answers come from.",
    cx="O(1)|*O(n)|O(n²)|O(2ⁿ)",
    expl="ways(i) = ways(i − 1) if the one-digit piece is valid, plus ways(i − 2) if the two-digit piece is 10–26. One pass with two variables: O(n).",
    hint="The last piece is either one digit (1–9) or two digits (10–26). Add up the ways for each.",
    steps="prev2, prev1 = 1, 1 (empty prefix, and the first digit is handled in the loop).\nFor each i: cur = prev1 if s[i] != '0' else 0; if s[i−1:i+1] is 10–26, cur += prev2.\nShift and return prev1. (If s starts with '0', return 0.)",
    py='''
def num_decodings(s):
    if s[0] == '0':
        return 0
    prev2, prev1 = 1, 1
    for i in range(1, len(s)):
        cur = prev1 if s[i] != '0' else 0
        if 10 <= int(s[i - 1:i + 1]) <= 26:
            cur += prev2
        prev2, prev1 = prev1, cur
    return prev1
''',
    cpp='''
int numDecodings(const string& s) {
    if (s[0] == '0') return 0;
    int prev2 = 1, prev1 = 1;
    for (size_t i = 1; i < s.size(); i++) {
        int cur = s[i] != '0' ? prev1 : 0;
        int two = (s[i - 1] - '0') * 10 + (s[i] - '0');
        if (two >= 10 && two <= 26) cur += prev2;
        prev2 = prev1;
        prev1 = cur;
    }
    return prev1;
}
''',
    pyd="print(_out(num_decodings(_line(0).strip())))",
    cppd='cout << _out(numDecodings(_words(0)[0])) << "\\n";',
    tests=["12", "226", "06"],
    hidden=["10", "100", "2101", "11106", "1"])

add(id="word-break", title="Word Break", skill="Dynamic programming", d=2,
    brief="Check whether a string can be split into dictionary words.",
    prompt="Return true if s can be split into a sequence of one or more words from the dictionary. A word may be used more than once.\nInput: line 1 s, line 2 the dictionary words.",
    ask=["Can I use the same dictionary word more than once?", "Must the words cover the whole string, with nothing left over?",
         "Should I return the split itself?", "Are the dictionary words sorted?"],
    why="Only true/false is asked, and the dictionary goes into a set anyway. Reusing words, and covering every letter, decide which strings count.",
    cx="O(n)|O(n log n)|*O(n²·L)|O(2ⁿ)",
    expl="ok[i] says whether s[:i] can be split. For each i, try every j < i and check s[j:i] in the set, which costs O(L) to slice and hash: O(n²·L) overall.",
    hint="ok[i] is true when some earlier ok[j] is true and s[j:i] is a word.",
    steps="ok = [True] + [False] * n.\nFor i from 1 to n: for j from 0 to i − 1: if ok[j] and s[j:i] is a word, set ok[i] = True and stop.\nReturn ok[n].",
    py='''
def word_break(s, words):
    word_set = set(words)
    ok = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        for j in range(i):
            if ok[j] and s[j:i] in word_set:
                ok[i] = True
                break
    return ok[len(s)]
''',
    cpp='''
bool wordBreak(const string& s, const vector<string>& words) {
    unordered_set<string> wordSet(words.begin(), words.end());
    vector<bool> ok(s.size() + 1, false);
    ok[0] = true;
    for (size_t i = 1; i <= s.size(); i++) {
        for (size_t j = 0; j < i; j++) {
            if (ok[j] && wordSet.count(s.substr(j, i - j))) {
                ok[i] = true;
                break;
            }
        }
    }
    return ok[s.size()];
}
''',
    pyd="print(_out(word_break(_line(0).strip(), _words(1))))",
    cppd='cout << _out(wordBreak(_words(0)[0], _words(1))) << "\\n";',
    tests=["leetcode\nleet code", "applepenapple\napple pen", "catsandog\ncats dog sand and cat"],
    hidden=["aaaaaaa\naaaa aaa", "ab\na", "cars\ncar ca rs", "aaaaaaaaaaaaaaaaaaaaab\na aa aaa aaaa"])

add(id="max-product-subarray", title="Maximum Product Subarray", skill="Dynamic programming", d=2,
    brief="Find the subarray with the largest product.",
    prompt="Return the largest product of any contiguous, non-empty subarray. The numbers can be negative or zero.\nInput: the numbers.",
    ask=["Must the subarray be contiguous?", "Can the subarray be empty?",
         "Will the product fit in a normal integer?", "Should I return where the subarray starts?"],
    why="The product is guaranteed to fit, and only the product is asked. Contiguity defines the problem, and empty vs non-empty decides the answer for an all-negative array.",
    cx="O(1)|*O(n)|O(n log n)|O(n²)",
    expl="Track both the largest and the smallest product ending at each index, because a negative number swaps them. One pass: O(n).",
    hint="A very negative product can become the biggest after one more negative number. Keep the min as well as the max.",
    steps="hi = lo = best = nums[0].\nFor each later x: candidates are x, hi·x and lo·x.\nhi = max of them, lo = min of them; best = max(best, hi).\nReturn best.",
    py='''
def max_product(nums):
    hi = lo = best = nums[0]
    for x in nums[1:]:
        candidates = (x, hi * x, lo * x)
        hi, lo = max(candidates), min(candidates)
        best = max(best, hi)
    return best
''',
    cpp='''
int maxProduct(const vector<int>& nums) {
    long long hi = nums[0], lo = nums[0], best = nums[0];
    for (size_t i = 1; i < nums.size(); i++) {
        long long x = nums[i];
        long long a = hi * x, b = lo * x;
        hi = max({x, a, b});
        lo = min({x, a, b});
        best = max(best, hi);
    }
    return (int)best;
}
''',
    pyd="print(_out(max_product(_ints(0))))",
    cppd='cout << _out(maxProduct(_ints(0))) << "\\n";',
    tests=["2 3 -2 4", "-2 0 -1", "-3"],
    hidden=["-2 3 -4", "0 2", "-2 -3 0 -2 -40", "2 -5 -2 -4 3"])

add(id="longest-palindromic-substring", title="Longest Palindromic Substring", skill="Dynamic programming", d=2,
    brief="Find the longest palindrome inside a string.",
    prompt="Return the longest contiguous substring of s that reads the same forwards and backwards. If several have the same length, return the one that starts first.\nInput: the string.",
    ask=["If two palindromes tie for longest, which one do you want?", "Must the palindrome be contiguous?",
         "Is the comparison case-sensitive?", "Can s contain spaces?"],
    why="s is lowercase letters only, so case and spaces don't come up. The tie-break picks one answer out of several, and contiguous vs subsequence is a different problem altogether.",
    cx="O(n)|O(n log n)|*O(n²)|O(n³)",
    expl="Expand around each of the 2n − 1 centres (letters and gaps). Each expansion is at most O(n): O(n²) time and O(1) space.",
    hint="Every palindrome has a centre: a letter (odd length) or a gap between two letters (even length). Grow outwards from each one.",
    steps="best = s[0].\nFor each centre i, expand from (i, i) and from (i, i + 1) while the ends match.\nKeep the longest; use > (not ≥) so earlier ties win.\nReturn best.",
    py='''
def longest_palindrome(s):
    start, length = 0, 1
    for i in range(len(s)):
        for lo, hi in ((i, i), (i, i + 1)):
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                lo -= 1
                hi += 1
            if hi - lo - 1 > length:
                start, length = lo + 1, hi - lo - 1
    return s[start:start + length]
''',
    cpp='''
string longestPalindrome(const string& s) {
    int start = 0, length = 1, n = (int)s.size();
    for (int i = 0; i < n; i++) {
        for (int k = 0; k < 2; k++) {
            int lo = i, hi = i + k;
            while (lo >= 0 && hi < n && s[lo] == s[hi]) {
                lo--;
                hi++;
            }
            if (hi - lo - 1 > length) {
                start = lo + 1;
                length = hi - lo - 1;
            }
        }
    }
    return s.substr(start, length);
}
''',
    pyd="print(_out(longest_palindrome(_line(0).strip())))",
    cppd='cout << _out(longestPalindrome(_words(0)[0])) << "\\n";',
    tests=["babad", "cbbd", "a"],
    hidden=["ac", "forgeeksskeegfor", "abacdfgdcaba", "aaaa"])

add(id="palindromic-substrings", title="Palindromic Substrings", skill="Dynamic programming", d=2,
    brief="Count the palindromes inside a string.",
    prompt="Return how many substrings of s are palindromes. Substrings at different positions count separately, even if they're the same text.\nInput: the string.",
    ask=["Do the same letters at two different positions count twice?", "Does a single letter count as a palindrome?",
         "Should I list the palindromes?", "Is s ever empty?"],
    why="Only the count is asked, and s always has at least one letter. Counting by position and counting single letters both change the total a lot.",
    cx="O(n)|O(n log n)|*O(n²)|O(n³)",
    expl="Expand around each of the 2n − 1 centres and count every successful step. O(n²) time, O(1) space.",
    hint="Expand around every centre, as for the longest palindrome, but count each step instead of tracking the longest.",
    steps="count = 0.\nFor each centre i, expand from (i, i) and from (i, i + 1).\nEach time the ends match, count += 1 and widen.\nReturn count.",
    py='''
def count_substrings(s):
    count = 0
    for i in range(len(s)):
        for lo, hi in ((i, i), (i, i + 1)):
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                count += 1
                lo -= 1
                hi += 1
    return count
''',
    cpp='''
int countSubstrings(const string& s) {
    int count = 0, n = (int)s.size();
    for (int i = 0; i < n; i++) {
        for (int k = 0; k < 2; k++) {
            int lo = i, hi = i + k;
            while (lo >= 0 && hi < n && s[lo] == s[hi]) {
                count++;
                lo--;
                hi++;
            }
        }
    }
    return count;
}
''',
    pyd="print(_out(count_substrings(_line(0).strip())))",
    cppd='cout << _out(countSubstrings(_words(0)[0])) << "\\n";',
    tests=["abc", "aaa", "a"],
    hidden=["abba", "racecar", "aabaa"])

# ---------------------------------------------------------------- 2-D

add(id="unique-paths", title="Unique Paths", skill="Dynamic programming", d=2,
    brief="Count the paths across a grid.",
    prompt="A robot starts in the top-left corner of an m × n grid and can only move right or down. Return how many different paths reach the bottom-right corner.\nInput: m and n.",
    ask=["Can the robot only move right or down?", "Do the start and end corners count as part of the grid (an m × n board of cells)?",
         "Are there any blocked cells?", "Should I list the paths?"],
    why="There are no obstacles in this version, and only the count is asked. The allowed moves and how the grid is measured decide the number.",
    cx="O(m + n)|*O(m·n)|O(m·n·log)|O(2^(m+n))",
    expl="paths[r][c] = paths[r − 1][c] + paths[r][c − 1]. Filling the grid row by row with one array costs O(m·n) time and O(n) space.",
    hint="The number of ways into a cell is the ways into the cell above plus the ways into the cell to the left.",
    steps="row = [1] * n.\nRepeat m − 1 times: for c from 1 to n − 1: row[c] += row[c − 1].\nReturn row[n − 1].",
    py='''
def unique_paths(m, n):
    row = [1] * n
    for _ in range(m - 1):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]
''',
    cpp='''
long long uniquePaths(int m, int n) {
    vector<long long> row(n, 1);
    for (int r = 1; r < m; r++)
        for (int c = 1; c < n; c++) row[c] += row[c - 1];
    return row[n - 1];
}
''',
    pyd="m, n = _ints(0)\nprint(_out(unique_paths(m, n)))",
    cppd='auto mn = _ints(0);\ncout << _out(uniquePaths(mn[0], mn[1])) << "\\n";',
    tests=["3 7", "3 2", "1 1"],
    hidden=["7 3", "10 10", "1 9", "16 16"])

add(id="lcs", title="Longest Common Subsequence", skill="Dynamic programming", d=2,
    brief="Find how long a common subsequence two strings share.",
    prompt="A subsequence keeps some letters of a string in order, not necessarily next to each other. Return the length of the longest subsequence the two strings share, or 0 if they share none.\nInput: line 1 text1, line 2 text2.",
    ask=["Can the shared letters be spread out, or must they be next to each other?", "Should I return the length or the subsequence itself?",
         "Are the strings the same length?", "Is the comparison case-sensitive?"],
    why="The lengths can differ without changing anything, and the input is lowercase. Subsequence vs substring is the key definition, and the output asked for is just the length.",
    cx="O(m + n)|O(m log n)|*O(m·n)|O(2ᵐ)",
    expl="dp[i][j] = LCS of the first i and j letters. If the letters match, it's dp[i−1][j−1] + 1; otherwise max(dp[i−1][j], dp[i][j−1]). An (m+1)×(n+1) table: O(m·n).",
    hint="Compare the last letters. If they match, both use them; if not, drop the last letter of one string or the other.",
    steps="dp = (m + 1) × (n + 1) zeros.\nFor i, j from 1: dp[i][j] = dp[i−1][j−1] + 1 if a[i−1] == b[j−1], else max(dp[i−1][j], dp[i][j−1]).\nReturn dp[m][n].",
    py='''
def lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[len(a)][len(b)]
''',
    cpp='''
int lcs(const string& a, const string& b) {
    vector<vector<int>> dp(a.size() + 1, vector<int>(b.size() + 1, 0));
    for (size_t i = 1; i <= a.size(); i++) {
        for (size_t j = 1; j <= b.size(); j++) {
            if (a[i - 1] == b[j - 1]) dp[i][j] = dp[i - 1][j - 1] + 1;
            else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
        }
    }
    return dp[a.size()][b.size()];
}
''',
    pyd="print(_out(lcs(_line(0).strip(), _line(1).strip())))",
    cppd='cout << _out(lcs(_line(0), _line(1))) << "\\n";',
    tests=["abcde\nace", "abc\nabc", "abc\ndef"],
    hidden=["bsbininm\njmjkbkjkv", "oxcpqrsvwf\nshmtulqrypy", "a\na", "abcba\nabcbcba"])

add(id="edit-distance", title="Edit Distance", skill="Dynamic programming", d=3,
    brief="Find the fewest edits that turn one word into another.",
    prompt="One edit inserts a letter, deletes a letter, or replaces a letter. Return the fewest edits that turn word1 into word2. Either word may be empty.\nInput: line 1 word1, line 2 word2 (a line may be empty).",
    ask=["Which edits are allowed: insert, delete and replace?", "Does each edit cost the same?",
         "Should I return the list of edits?", "Are the words always the same length?"],
    why="Only the count is asked, and the words can have different lengths. Which operations exist and what each costs are exactly what the recurrence is built from.",
    cx="O(m + n)|O(m log n)|*O(m·n)|O(3^(m+n))",
    expl="dp[i][j] = the distance between the first i letters of word1 and the first j of word2. Each cell takes O(1) from three neighbours: O(m·n).",
    hint="If the last letters match, no edit is needed for them. Otherwise take 1 + the best of insert, delete or replace.",
    steps="dp[i][0] = i, dp[0][j] = j.\nIf a[i−1] == b[j−1]: dp[i][j] = dp[i−1][j−1].\nElse: dp[i][j] = 1 + min(dp[i−1][j], dp[i][j−1], dp[i−1][j−1]).\nReturn dp[m][n].",
    py='''
def min_distance(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]
''',
    cpp='''
int minDistance(const string& a, const string& b) {
    int m = (int)a.size(), n = (int)b.size();
    vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));
    for (int i = 0; i <= m; i++) dp[i][0] = i;
    for (int j = 0; j <= n; j++) dp[0][j] = j;
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (a[i - 1] == b[j - 1]) dp[i][j] = dp[i - 1][j - 1];
            else dp[i][j] = 1 + min({dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]});
        }
    }
    return dp[m][n];
}
''',
    pyd="print(_out(min_distance(_line(0).strip(), _line(1).strip())))",
    cppd='cout << _out(minDistance(_line(0), _line(1))) << "\\n";',
    tests=["horse\nros", "intention\nexecution", "\nabc"],
    hidden=["abc\nabc", "kitten\nsitting", "a\n", "sunday\nsaturday"])

add(id="interleaving-string", title="Interleaving String", skill="Dynamic programming", d=3,
    brief="Check whether one string is two others shuffled together.",
    prompt="Return true if s3 can be made by interleaving s1 and s2: merging their letters while keeping each string's own order. Any string may be empty.\nInput: line 1 s1, line 2 s2, line 3 s3 (a line may be empty).",
    ask=["Must the letters of s1 stay in their original order inside s3?", "Must s3 use every letter of s1 and s2, with nothing extra?",
         "Do the pieces have to alternate, one from s1 then one from s2?", "Should I return how they interleave?"],
    why="The pieces don't have to alternate in any fixed pattern, and only true/false is asked. Keeping each string's order and using every letter are what make an interleaving.",
    cx="O(m + n)|O(m log n)|*O(m·n)|O(2^(m+n))",
    expl="dp[i][j] is true when the first i letters of s1 and the first j of s2 interleave to the first i + j letters of s3. Each of the (m+1)(n+1) cells is O(1).",
    hint="The next letter of s3 must come from s1 or from s2. Track how many letters of each you've used so far.",
    steps="If len(s1) + len(s2) != len(s3), return false.\ndp[0][0] = true.\ndp[i][j] = (dp[i−1][j] and s1[i−1] == s3[i+j−1]) or (dp[i][j−1] and s2[j−1] == s3[i+j−1]).\nReturn dp[m][n].",
    py='''
def is_interleave(s1, s2, s3):
    m, n = len(s1), len(s2)
    if m + n != len(s3):
        return False
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for i in range(m + 1):
        for j in range(n + 1):
            if i > 0 and dp[i - 1][j] and s1[i - 1] == s3[i + j - 1]:
                dp[i][j] = True
            if j > 0 and dp[i][j - 1] and s2[j - 1] == s3[i + j - 1]:
                dp[i][j] = True
    return dp[m][n]
''',
    cpp='''
bool isInterleave(const string& s1, const string& s2, const string& s3) {
    size_t m = s1.size(), n = s2.size();
    if (m + n != s3.size()) return false;
    vector<vector<bool>> dp(m + 1, vector<bool>(n + 1, false));
    dp[0][0] = true;
    for (size_t i = 0; i <= m; i++) {
        for (size_t j = 0; j <= n; j++) {
            if (i > 0 && dp[i - 1][j] && s1[i - 1] == s3[i + j - 1]) dp[i][j] = true;
            if (j > 0 && dp[i][j - 1] && s2[j - 1] == s3[i + j - 1]) dp[i][j] = true;
        }
    }
    return dp[m][n];
}
''',
    pyd="print(_out(is_interleave(_line(0).strip(), _line(1).strip(), _line(2).strip())))",
    cppd='cout << _out(isInterleave(_line(0), _line(1), _line(2))) << "\\n";',
    tests=["aabcc\ndbbca\naadbbcbcac", "aabcc\ndbbca\naadbbbaccc", "\n\n"],
    hidden=["a\nb\nab", "abc\n\nabc", "ab\ncd\nacdb", "ab\ncd\nadcb", "aa\nab\naaba"])

add(id="distinct-subsequences", title="Distinct Subsequences", skill="Dynamic programming", d=3,
    brief="Count the ways one string appears inside another as a subsequence.",
    prompt="Return how many different ways t can be picked out of s as a subsequence, choosing letters of s in order. Two ways are different if they use different positions in s.\nInput: line 1 s, line 2 t.",
    ask=["Are two ways different if they pick different positions, even when the letters are the same?", "Do the letters have to keep their order from s?",
         "Must the picked letters be next to each other in s?", "Can I return the positions as well?"],
    why="A subsequence doesn't need neighbouring letters, and only the count is asked. Counting by position, and keeping the order, define what a \"way\" is.",
    cx="O(m + n)|O(m log n)|*O(m·n)|O(2ᵐ)",
    expl="dp[j] counts the ways to form t[:j] from the letters seen so far. For each letter of s, update j from right to left so each letter is used at most once per way: O(m·n).",
    hint="For each letter of s that matches t[j], you can either use it for t[j] or skip it.",
    steps="dp = [1] + [0] * len(t).\nFor each letter c of s: for j from len(t) down to 1: if t[j−1] == c, dp[j] += dp[j−1].\nReturn dp[len(t)].",
    py='''
def num_distinct(s, t):
    dp = [1] + [0] * len(t)
    for c in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == c:
                dp[j] += dp[j - 1]
    return dp[len(t)]
''',
    cpp='''
long long numDistinct(const string& s, const string& t) {
    vector<long long> dp(t.size() + 1, 0);
    dp[0] = 1;
    for (char c : s)
        for (size_t j = t.size(); j >= 1; j--)
            if (t[j - 1] == c) dp[j] += dp[j - 1];
    return dp[t.size()];
}
''',
    pyd="print(_out(num_distinct(_line(0).strip(), _line(1).strip())))",
    cppd='cout << _out(numDistinct(_line(0), _line(1))) << "\\n";',
    tests=["rabbbit\nrabbit", "babgbag\nbag", "abc\nd"],
    hidden=["aaa\na", "aaaa\naa", "abc\nabc", "ababab\nab"])

add(id="regex-matching", title="Regular Expression Matching", skill="Dynamic programming", d=3,
    brief="Check whether a string matches a simple pattern.",
    prompt="The pattern p uses '.' to match any single letter and '*' to match zero or more of the letter just before it. The match must cover the whole of s. Return true or false.\nInput: line 1 s, line 2 p (s may be empty).",
    ask=["Does '*' repeat the letter before it, rather than matching any text by itself?", "Must the pattern match the whole string, not just part of it?",
         "Can the pattern contain other symbols, like '+' or '?'?", "Should I use the language's built-in regex?"],
    why="Only '.' and '*' appear, and a built-in regex skips the point. What '*' attaches to, and matching the whole string, change most answers.",
    cx="O(m + n)|O(m log n)|*O(m·n)|O(2^(m+n))",
    expl="dp[i][j] says whether s[i:] matches p[j:]. Each of the (m+1)(n+1) states is filled once in O(1): O(m·n).",
    hint="When the next pattern letter is followed by '*', either skip both (zero copies) or, if the first letter matches, use one copy and stay on the same pattern.",
    steps="match(i, j): if j == len(p), return i == len(s).\nfirst = i < len(s) and p[j] in (s[i], '.').\nIf p[j+1] == '*': return match(i, j + 2) or (first and match(i + 1, j)).\nElse: return first and match(i + 1, j + 1). Memoise on (i, j).",
    py='''
def is_match(s, p):
    @lru_cache(maxsize=None)
    def match(i, j):
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], '.')
        if j + 1 < len(p) and p[j + 1] == '*':
            return match(i, j + 2) or (first and match(i + 1, j))
        return first and match(i + 1, j + 1)

    return match(0, 0)
''',
    cpp='''
bool isMatch(const string& s, const string& p) {
    int m = (int)s.size(), n = (int)p.size();
    vector<vector<bool>> dp(m + 1, vector<bool>(n + 1, false));
    dp[m][n] = true;
    for (int i = m; i >= 0; i--) {
        for (int j = n - 1; j >= 0; j--) {
            bool first = i < m && (p[j] == s[i] || p[j] == '.');
            if (j + 1 < n && p[j + 1] == '*') dp[i][j] = dp[i][j + 2] || (first && dp[i + 1][j]);
            else dp[i][j] = first && dp[i + 1][j + 1];
        }
    }
    return dp[0][0];
}
''',
    pyd="print(_out(is_match(_line(0).strip(), _line(1).strip())))",
    cppd='cout << _out(isMatch(_line(0), _line(1))) << "\\n";',
    tests=["aa\na", "aa\na*", "ab\n.*"],
    hidden=["aab\nc*a*b", "mississippi\nmis*is*p*.", "\na*b*", "ab\n.*c", "aaa\nab*a*c*a"])

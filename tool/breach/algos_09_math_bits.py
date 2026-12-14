"""Math, geometry (matrices) and bit manipulation."""
from algo_lib import add

add(id="rotate-image", title="Rotate Image", skill="Matrices", d=2,
    brief="Rotate a square image by 90 degrees.",
    prompt="Rotate the n × n matrix 90 degrees clockwise, in place: change the matrix you're given instead of building a new one.\nInput: one row per line. The driver prints the matrix afterwards.",
    ask=["Clockwise or anticlockwise?", "Must I change the matrix in place, without making a second one?",
         "Can the values be negative?", "Will n always be even?"],
    why="The values and n's parity don't change the method. The direction decides where each value ends up, and in place rules out the easy copy.",
    cx="O(n)|*O(n²)|O(n² log n)|O(n³)",
    expl="Transpose (swap across the main diagonal), then reverse each row. Each cell moves a constant number of times: O(n²) time, O(1) extra space.",
    hint="A clockwise rotation = transpose, then flip each row left to right.",
    steps="For i < j: swap m[i][j] and m[j][i].\nReverse every row.",
    py='''
def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
''',
    cpp='''
void rotate(vector<vector<int>>& matrix) {
    int n = (int)matrix.size();
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) swap(matrix[i][j], matrix[j][i]);
    for (auto& row : matrix) reverse(row.begin(), row.end());
}
''',
    pyd="m = _grid(0)\nrotate(m)\nprint(_out(m))",
    cppd='auto m = _grid(0);\nrotate(m);\ncout << _out(m) << "\\n";',
    tests=["1 2 3\n4 5 6\n7 8 9", "5 1 9 11\n2 4 8 10\n13 3 6 7\n15 14 12 16", "1"],
    hidden=["1 2\n3 4", "-1 0\n0 -1", "1 2 3 4 5\n6 7 8 9 10\n11 12 13 14 15\n16 17 18 19 20\n21 22 23 24 25"])

add(id="spiral-matrix", title="Spiral Matrix", skill="Matrices", d=2,
    brief="Read a matrix in a spiral.",
    prompt="Return every value of the m × n matrix in spiral order: along the top row left to right, down the right column, back along the bottom row, up the left column, then inwards.\nInput: one row per line.",
    ask=["Does the spiral go clockwise, starting at the top-left?", "Can the matrix be a single row or a single column?",
         "Can I change the matrix as I read it?", "Will the values be unique?"],
    why="Changing the matrix is your choice, and repeated values don't matter. The direction sets the order, and single rows or columns are where spiral code most often visits a cell twice.",
    cx="O(m + n)|*O(m·n)|O(m·n·log)|O((m·n)²)",
    expl="Shrink four borders (top, bottom, left, right) after reading each side. Every value is read once: O(m·n).",
    hint="Keep top, bottom, left and right borders. Read one side, then move that border inwards.",
    steps="top, bottom, left, right = 0, m − 1, 0, n − 1.\nWhile top ≤ bottom and left ≤ right: read the top row and move top down; read the right column and move right in.\nIf top ≤ bottom: read the bottom row backwards and move bottom up.\nIf left ≤ right: read the left column upwards and move left in.",
    py='''
def spiral_order(matrix):
    out = []
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            out.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):
            out.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                out.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                out.append(matrix[r][left])
            left += 1
    return out
''',
    cpp='''
vector<int> spiralOrder(const vector<vector<int>>& matrix) {
    vector<int> out;
    int top = 0, bottom = (int)matrix.size() - 1, left = 0, right = (int)matrix[0].size() - 1;
    while (top <= bottom && left <= right) {
        for (int c = left; c <= right; c++) out.push_back(matrix[top][c]);
        top++;
        for (int r = top; r <= bottom; r++) out.push_back(matrix[r][right]);
        right--;
        if (top <= bottom) {
            for (int c = right; c >= left; c--) out.push_back(matrix[bottom][c]);
            bottom--;
        }
        if (left <= right) {
            for (int r = bottom; r >= top; r--) out.push_back(matrix[r][left]);
            left++;
        }
    }
    return out;
}
''',
    pyd="print(_out(spiral_order(_grid(0))))",
    cppd='cout << _out(spiralOrder(_grid(0))) << "\\n";',
    tests=["1 2 3\n4 5 6\n7 8 9", "1 2 3 4\n5 6 7 8\n9 10 11 12", "7"],
    hidden=["1 2 3 4", "1\n2\n3", "1 2\n3 4\n5 6", "1 2 3\n4 5 6"])

add(id="set-matrix-zeroes", title="Set Matrix Zeroes", skill="Matrices", d=2,
    brief="Spread every zero in a matrix across its row and column.",
    prompt="For every cell that holds 0 in the original matrix, set its whole row and column to 0. Change the matrix in place.\nInput: one row per line. The driver prints the matrix afterwards.",
    ask=["Should only the zeros that were there at the start spread, not the new ones?", "Must I change the matrix in place?",
         "Can the matrix contain negative numbers?", "Should I return how many cells changed?"],
    why="Negative values change nothing, and only the matrix is checked. If new zeros spread too, the whole matrix fills with zeros, and in place is what makes the O(1)-space trick worth learning.",
    cx="O(m + n)|*O(m·n)|O(m·n·(m + n))|O((m·n)²)",
    expl="Record which rows and columns have a zero (sets, or the first row and column as markers), then make a second pass to clear them: O(m·n) time.",
    hint="Don't clear as you go, or new zeros spread too. Note the rows and columns first, then clear them.",
    steps="rows, cols = set(), set().\nPass 1: for every zero at (r, c), add r to rows and c to cols.\nPass 2: set cell (r, c) to 0 if r is in rows or c is in cols.",
    py='''
def set_zeroes(matrix):
    rows, cols = set(), set()
    for r, row in enumerate(matrix):
        for c, v in enumerate(row):
            if v == 0:
                rows.add(r)
                cols.add(c)
    for r, row in enumerate(matrix):
        for c in range(len(row)):
            if r in rows or c in cols:
                row[c] = 0
''',
    cpp='''
void setZeroes(vector<vector<int>>& matrix) {
    int m = (int)matrix.size(), n = (int)matrix[0].size();
    vector<bool> rows(m, false), cols(n, false);
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++)
            if (matrix[r][c] == 0) rows[r] = cols[c] = true;
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++)
            if (rows[r] || cols[c]) matrix[r][c] = 0;
}
''',
    pyd="m = _grid(0)\nset_zeroes(m)\nprint(_out(m))",
    cppd='auto m = _grid(0);\nsetZeroes(m);\ncout << _out(m) << "\\n";',
    tests=["1 1 1\n1 0 1\n1 1 1", "0 1 2 0\n3 4 5 2\n1 3 1 5", "5"],
    hidden=["0", "1 2\n3 0", "1 2 3\n4 5 6", "-1 0 3\n4 5 6\n7 8 0"])

add(id="pow-x-n", title="Pow(x, n)", skill="Math", d=2,
    brief="Raise a number to a power, quickly.",
    prompt="Return x raised to the power n. n is an integer and may be negative or zero; x is a decimal number. Don't use the built-in power function.\nInput: x and n. The driver prints the result with 5 decimal places.",
    ask=["Can n be negative?", "Can n be very large, like two billion?",
         "Can I use the built-in pow?", "Should I round the answer myself?"],
    why="The brief already rules out pow, and the driver does the rounding. A negative n means taking a reciprocal, and a huge n is what rules out multiplying n times.",
    cx="O(1)|*O(log n)|O(√n)|O(n)",
    expl="Fast exponentiation: square x and halve n each step, multiplying the result in when n's lowest bit is 1. O(log n) multiplications.",
    hint="x¹⁰ = (x²)⁵. Square the base and halve the power each step.",
    steps="If n < 0: x = 1 / x, n = −n.\nresult = 1.\nWhile n > 0: if n is odd, result *= x; x *= x; n //= 2.\nReturn result.",
    py='''
def my_pow(x, n):
    if n < 0:
        x, n = 1 / x, -n
    result = 1.0
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result
''',
    cpp='''
double myPow(double x, long long n) {
    if (n < 0) {
        x = 1 / x;
        n = -n;
    }
    double result = 1.0;
    while (n > 0) {
        if (n & 1) result *= x;
        x *= x;
        n >>= 1;
    }
    return result;
}
''',
    pyd="w = _words(0)\nprint(_out(my_pow(float(w[0]), int(w[1]))))",
    cppd='auto w = _words(0);\ncout << _out(myPow(stod(w[0]), stoll(w[1]))) << "\\n";',
    tests=["2.00000 10", "2.10000 3", "2.00000 -2"],
    hidden=["1.00000 2147483647", "0.50000 -3", "-2.00000 3", "3.00000 0", "1.00001 123456"])

add(id="number-of-1-bits", title="Number of 1 Bits", skill="Bit manipulation", d=1,
    brief="Count the 1s in a number's binary form.",
    prompt="Return how many 1 bits the binary form of n has (its Hamming weight). n is a non-negative 32-bit integer.\nInput: n in decimal.",
    ask=["Is n unsigned, so it's never negative?", "Is n at most 32 bits?",
         "Can I convert n to a binary string and count the 1s?", "Should I return the bit positions?"],
    why="Converting to a string works, but bit tricks are what's being tested, and only the count is asked. Signed or unsigned, and the width, both matter when a 1 sits in the top bit.",
    cx="*O(1)|O(log n)|O(n)|O(n²)",
    expl="n & (n − 1) clears the lowest 1 bit, so the loop runs once per 1 bit: at most 32 times for a 32-bit number, which is O(1).",
    hint="n & (n − 1) removes the lowest 1 bit.",
    steps="count = 0.\nWhile n: n &= n − 1; count += 1.\nReturn count.",
    py='''
def hamming_weight(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count
''',
    cpp='''
int hammingWeight(uint32_t n) {
    int count = 0;
    while (n) {
        n &= n - 1;
        count++;
    }
    return count;
}
''',
    pyd="print(_out(hamming_weight(int(_words(0)[0]))))",
    cppd='cout << _out(hammingWeight((uint32_t)_ll(0))) << "\\n";',
    tests=["11", "128", "4294967293"],
    hidden=["0", "1", "4294967295", "2147483648", "1023"])

add(id="reverse-bits", title="Reverse Bits", skill="Bit manipulation", d=1,
    brief="Reverse the bits of a number.",
    prompt="Treat n as an unsigned 32-bit integer and reverse its 32 bits, so bit 0 becomes bit 31 and so on. Return the result as an unsigned integer.\nInput: n in decimal. Output: the result in decimal.",
    ask=["Should I reverse all 32 bits, including the leading zeros?", "Should the result be treated as unsigned?",
         "Will this be called many times with different numbers?", "Can I use a string of 0s and 1s?"],
    why="Repeated calls only matter for caching, and a string works but misses the point. Counting the leading zeros and keeping the result unsigned are what make 1 come out as 2147483648.",
    cx="*O(1)|O(log n)|O(n)|O(n²)",
    expl="Exactly 32 steps, each shifting one bit off n and onto the result: O(1).",
    hint="Take n's lowest bit, push it onto the result from the right, and shift n right. Do that 32 times.",
    steps="result = 0.\nRepeat 32 times: result = (result << 1) | (n & 1); n >>= 1.\nReturn result.",
    py='''
def reverse_bits(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result
''',
    cpp='''
uint32_t reverseBits(uint32_t n) {
    uint32_t result = 0;
    for (int i = 0; i < 32; i++) {
        result = (result << 1) | (n & 1);
        n >>= 1;
    }
    return result;
}
''',
    pyd="print(_out(reverse_bits(int(_words(0)[0]))))",
    cppd='cout << _out(reverseBits((uint32_t)_ll(0))) << "\\n";',
    tests=["43261596", "4294967293", "1"],
    hidden=["0", "4294967295", "2147483648", "6"])

add(id="happy-number", title="Happy Number", skill="Math", d=1,
    brief="Check whether a number is happy.",
    prompt="Replace the number with the sum of the squares of its digits, and repeat. If this reaches 1, the number is happy; otherwise it loops forever without reaching 1. Return true if n is happy.\nInput: n (a positive integer).",
    ask=["If it never reaches 1, does it end up repeating a cycle?", "Does it count as happy only if it reaches exactly 1?",
         "Can n be zero or negative?", "Should I print each step?"],
    why="n is always positive, and printing steps would break the output. Knowing unhappy numbers cycle is what tells you how to stop, and 1 is the only finish line.",
    cx="*O(log n)|O(√n)|O(n)|O(n log n)",
    expl="Each step shrinks a big number to about 81 × its digit count, so the values quickly fall below a few hundred. Cycle detection then takes a bounded number of steps: O(log n) for the digit sums.",
    hint="An unhappy number goes round in a cycle. Remember the numbers you've seen, or use a fast and a slow pointer.",
    steps="seen = set().\nWhile n != 1 and n not in seen: add n, then n = the sum of its squared digits.\nReturn n == 1.",
    py='''
def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1
''',
    cpp='''
bool isHappy(int n) {
    unordered_set<int> seen;
    while (n != 1 && !seen.count(n)) {
        seen.insert(n);
        int next = 0;
        while (n) {
            next += (n % 10) * (n % 10);
            n /= 10;
        }
        n = next;
    }
    return n == 1;
}
''',
    pyd="print(_out(is_happy(_int(0))))",
    cppd='cout << _out(isHappy(_int(0))) << "\\n";',
    tests=["19", "2", "1"],
    hidden=["7", "4", "100", "2147483647", "1111111"])

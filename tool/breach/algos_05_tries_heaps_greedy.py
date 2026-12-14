"""Tries, heaps, intervals, greedy, design."""
from algo_lib import add


def ops_driver_py(cls, dispatch):
    return f'''
obj = {cls}()
out = []
for i in range(len(_LINES)):
    w = _words(i)
    if not w:
        continue
{dispatch}
print('\\n'.join(out))
'''


add(id="trie", title="Implement Trie (Prefix Tree)", skill="Tries", d=2,
    brief="Build a prefix tree for storing words.",
    prompt="Implement Trie with insert(word); search(word), true only if that exact word was inserted; and starts_with(prefix) (startsWith in C++), true if any inserted word begins with prefix. A word counts as a prefix of itself. Words are lowercase letters.\nInput: one operation per line, like \"insert apple\", \"search app\" or \"startsWith app\". The driver prints true/false for search and startsWith.",
    ask=["Should search only match whole words that were inserted?", "Does a word count as a prefix of itself?",
         "Can I just keep the words in a set?", "Will words ever be deleted?"],
    why="A plain set can't answer prefix questions quickly, and nothing asks for deletion. Whole-word matching, and whether a word is its own prefix, decide what search and startsWith return.",
    cx="*O(L)|O(log n)|O(n)|O(n·L)",
    expl="Every operation walks one node per letter: O(L) for a word of length L, however many words are stored.",
    hint="Each node holds a map from letter to child, plus a flag for whether a word ends there.",
    steps="Node: children + is_end flag.\ninsert: walk (creating as needed) a child per letter; mark the last node is_end.\nsearch: walk the letters; true if every letter exists and the last node is_end.\nstarts_with: walk the letters; true if every letter exists.",
    py='''
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def _walk(self, s):
        node = self.root
        for ch in s:
            node = node.children.get(ch)
            if not node:
                return None
        return node

    def search(self, word):
        node = self._walk(word)
        return bool(node and node.is_end)

    def starts_with(self, prefix):
        return self._walk(prefix) is not None
''',
    py_starter_code='''class Trie:
    def __init__(self):
        # your code here
        pass

    def insert(self, word):
        # your code here
        pass

    def search(self, word):
        # your code here
        pass

    def starts_with(self, prefix):
        # your code here
        pass
''',
    cpp='''
struct TrieNode {
    TrieNode* next[26] = {};
    bool isEnd = false;
};

class Trie {
public:
    void insert(const string& word) {
        TrieNode* node = &root;
        for (char c : word) {
            if (!node->next[c - 'a']) node->next[c - 'a'] = new TrieNode();
            node = node->next[c - 'a'];
        }
        node->isEnd = true;
    }

    bool search(const string& word) {
        TrieNode* node = walk(word);
        return node && node->isEnd;
    }

    bool startsWith(const string& prefix) {
        return walk(prefix) != nullptr;
    }

private:
    TrieNode root;

    TrieNode* walk(const string& s) {
        TrieNode* node = &root;
        for (char c : s) {
            node = node->next[c - 'a'];
            if (!node) return nullptr;
        }
        return node;
    }
};
''',
    cpp_starter_code='''class Trie {
public:
    void insert(const string& word) {
        // your code here
    }

    bool search(const string& word) {
        // your code here
        return false;
    }

    bool startsWith(const string& prefix) {
        // your code here
        return false;
    }
};
''',
    pyd=ops_driver_py("Trie", '''    if w[0] == 'insert':
        obj.insert(w[1])
    elif w[0] == 'search':
        out.append(_out(obj.search(w[1])))
    else:
        out.append(_out(obj.starts_with(w[1])))'''),
    cppd='''Trie t;
for (size_t i = 0; i < _lines().size(); i++) {
    auto w = _words(i);
    if (w.empty()) continue;
    if (w[0] == "insert") t.insert(w[1]);
    else if (w[0] == "search") cout << _out(t.search(w[1])) << "\\n";
    else cout << _out(t.startsWith(w[1])) << "\\n";
}''',
    tests=["insert apple\nsearch apple\nsearch app\nstartsWith app\ninsert app\nsearch app",
           "insert a\nsearch a\nstartsWith b", "search x"],
    hidden=["insert car\ninsert cart\nsearch car\nsearch cart\nsearch ca\nstartsWith ca\nstartsWith carts",
            "insert hello\nstartsWith hello\nstartsWith helloo\nsearch hell",
            "insert ab\ninsert abc\ninsert b\nstartsWith a\nsearch abc\nsearch bc\nstartsWith bc"])

add(id="word-dictionary", title="Design Add and Search Words", skill="Tries", d=2,
    brief="Store words and search them with wildcards.",
    prompt="Implement WordDictionary with add_word(word) (addWord in C++) and search(word), which is true if any added word matches. In search, '.' matches exactly one letter of any kind, and the match must cover the whole word.\nInput: one operation per line, like \"addWord bad\" or \"search .ad\". The driver prints each search result.",
    ask=["What can a '.' match: one letter, or any run of letters?", "Does a match have to cover the whole word, not just its start?",
         "Can I keep the words in a list and check each one?", "Will the words be added in alphabetical order?"],
    why="Checking every word works, but it's the slow approach you'd pick against, and order doesn't matter. What '.' means and whole-word matching define a match.",
    cx="O(1)|*O(L)|O(n)|O(n·L)",
    expl="Adding, or searching without dots, walks one trie node per letter: O(L). Each '.' can branch into up to 26 children, so wildcard-heavy searches cost more.",
    hint="Use a trie. When search reaches a '.', try every child.",
    steps="Store the words in a trie.\nsearch(i, node): if i == len(word), return whether a word ends at node.\nIf word[i] is '.', try search(i + 1, child) for every child.\nOtherwise follow that letter's child, if it exists.",
    py='''
class WordDictionary:
    def __init__(self):
        self.root = {}

    def add_word(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node['$'] = True

    def search(self, word):
        def dfs(i, node):
            if i == len(word):
                return '$' in node
            ch = word[i]
            if ch == '.':
                return any(dfs(i + 1, child) for key, child in node.items() if key != '$')
            return ch in node and dfs(i + 1, node[ch])

        return dfs(0, self.root)
''',
    py_starter_code='''class WordDictionary:
    def __init__(self):
        # your code here
        pass

    def add_word(self, word):
        # your code here
        pass

    def search(self, word):
        # your code here
        pass
''',
    cpp='''
struct WNode {
    WNode* next[26] = {};
    bool isEnd = false;
};

class WordDictionary {
public:
    void addWord(const string& word) {
        WNode* node = &root;
        for (char c : word) {
            if (!node->next[c - 'a']) node->next[c - 'a'] = new WNode();
            node = node->next[c - 'a'];
        }
        node->isEnd = true;
    }

    bool search(const string& word) {
        return dfs(word, 0, &root);
    }

private:
    WNode root;

    bool dfs(const string& w, size_t i, WNode* node) {
        if (i == w.size()) return node->isEnd;
        if (w[i] == '.') {
            for (WNode* child : node->next)
                if (child && dfs(w, i + 1, child)) return true;
            return false;
        }
        WNode* child = node->next[w[i] - 'a'];
        return child && dfs(w, i + 1, child);
    }
};
''',
    cpp_starter_code='''class WordDictionary {
public:
    void addWord(const string& word) {
        // your code here
    }

    bool search(const string& word) {
        // your code here
        return false;
    }
};
''',
    pyd=ops_driver_py("WordDictionary", '''    if w[0] == 'addWord':
        obj.add_word(w[1])
    else:
        out.append(_out(obj.search(w[1])))'''),
    cppd='''WordDictionary d;
for (size_t i = 0; i < _lines().size(); i++) {
    auto w = _words(i);
    if (w.empty()) continue;
    if (w[0] == "addWord") d.addWord(w[1]);
    else cout << _out(d.search(w[1])) << "\\n";
}''',
    tests=["addWord bad\naddWord dad\naddWord mad\nsearch pad\nsearch bad\nsearch .ad\nsearch b..",
           "addWord a\nsearch .\nsearch a.", "search ..."],
    hidden=["addWord at\naddWord and\naddWord an\naddWord add\nsearch a\nsearch .at\naddWord bat\nsearch .at\nsearch an.\nsearch a.d.\nsearch b.\nsearch a.d\nsearch .",
            "addWord hello\nsearch h.ll.\nsearch h.l.\nsearch .....", "addWord xy\nsearch x\nsearch .y\nsearch xy."])

add(id="word-search-ii", title="Word Search II", skill="Tries", d=3,
    brief="Find which words from a list can be traced on a grid of letters.",
    prompt="Return every word from the list that can be traced on the grid by stepping between horizontally or vertically neighbouring cells, without using any cell twice in the same word.\nInput: line 1 the words, then the grid one row per line (letters, no spaces). Output (sorted for you): the words found.",
    ask=["Can one word use the same cell twice?", "Can I move diagonally?",
         "Should I run a separate search for every word?", "Will the grid always be square?"],
    why="Searching for each word separately works but is the slow approach, and the grid's shape doesn't matter. Reusing cells and diagonal moves define what a valid trace is.",
    cx="O(m·n)|O(m·n·W)|*O(m·n·4^L)|O(W!)",
    expl="Put the words in a trie, then explore from every cell while the path still matches a trie branch. Worst case O(m·n·4^L) for longest word length L, but sharing prefixes makes it far faster than one search per word.",
    hint="Put all the words in a trie, then explore the grid once, following the trie.",
    steps="Build a trie of the words, storing each word at its end node.\nFrom every cell, DFS while the path matches a trie branch.\nMark the cell as used, try the 4 neighbours, then unmark it.\nWhen you reach a node holding a word, record it and clear it so it isn't found twice.",
    py='''
def find_words(board, words):
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node['$'] = w
    rows, cols = len(board), len(board[0])
    found = []

    def dfs(r, c, node):
        ch = board[r][c]
        nxt = node.get(ch)
        if not nxt:
            return
        if '$' in nxt:
            found.append(nxt.pop('$'))
        board[r][c] = '#'
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '#':
                dfs(nr, nc, nxt)
        board[r][c] = ch

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)
    return found
''',
    cpp='''
struct WSNode {
    WSNode* next[26] = {};
    string word;
};

void searchCell(vector<vector<char>>& board, int r, int c, WSNode* node, vector<string>& found) {
    char ch = board[r][c];
    if (ch == '#' || !node->next[ch - 'a']) return;
    node = node->next[ch - 'a'];
    if (!node->word.empty()) {
        found.push_back(node->word);
        node->word.clear();
    }
    board[r][c] = '#';
    int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
    for (int k = 0; k < 4; k++) {
        int nr = r + dr[k], nc = c + dc[k];
        if (nr >= 0 && nr < (int)board.size() && nc >= 0 && nc < (int)board[0].size())
            searchCell(board, nr, nc, node, found);
    }
    board[r][c] = ch;
}

vector<string> findWords(vector<vector<char>>& board, const vector<string>& words) {
    WSNode* root = new WSNode();
    for (const string& w : words) {
        WSNode* node = root;
        for (char ch : w) {
            if (!node->next[ch - 'a']) node->next[ch - 'a'] = new WSNode();
            node = node->next[ch - 'a'];
        }
        node->word = w;
    }
    vector<string> found;
    for (int r = 0; r < (int)board.size(); r++)
        for (int c = 0; c < (int)board[0].size(); c++)
            searchCell(board, r, c, root, found);
    return found;
}
''',
    pyd="print(_out(_sorted(find_words(_cgrid(1), _words(0)))))",
    cppd='auto words = _words(0);\nauto board = _cgrid(1);\ncout << _out(_sorted(findWords(board, words))) << "\\n";',
    tests=["oath pea eat rain\noaan\netae\nihkr\niflv", "abcb\nab\ncd", "a\na"],
    hidden=["aaa aa\naa\naa", "ab ba abc\nab", "xyz\nab\ncd", "eat sea seat tea\nsea\nxat"])

add(id="kth-largest", title="Kth Largest Element in an Array", skill="Heap", d=2,
    brief="Find the k-th largest number in a list.",
    prompt="Return the k-th largest number in the list, counting from 1 (k = 1 is the maximum). Duplicates count separately: in 3 3 1, the 2nd largest is 3. Try not to sort the whole list.\nInput: line 1 the numbers, line 2 k.",
    ask=["Do duplicate numbers count separately?", "Is k counted from 1, with 1 meaning the largest?",
         "Can I use a heap?", "Will k always fit inside the list?"],
    why="A heap is a tool you choose, and k is always valid. Duplicates and how k is counted both change which number you return.",
    cx="O(n)|*O(n log k)|O(n log n)|O(n²)",
    expl="Keep a min-heap of the k largest numbers seen so far; anything bigger than its smallest replaces it. Each step costs log k: O(n log k). Quickselect averages O(n).",
    hint="Keep a min-heap of size k. Its smallest item is the answer at the end.",
    steps="heap = [].\nFor each number: push it; if the heap holds more than k, pop the smallest.\nReturn the heap's smallest.",
    py='''
def find_kth_largest(nums, k):
    heap = []
    for n in nums:
        heapq.heappush(heap, n)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
''',
    cpp='''
int findKthLargest(const vector<int>& nums, int k) {
    priority_queue<int, vector<int>, greater<int>> heap;
    for (int n : nums) {
        heap.push(n);
        if ((int)heap.size() > k) heap.pop();
    }
    return heap.top();
}
''',
    pyd="print(_out(find_kth_largest(_ints(0), _int(1))))",
    cppd='auto nums = _ints(0);\nint k = _int(1);\ncout << _out(findKthLargest(nums, k)) << "\\n";',
    tests=["3 2 1 5 6 4\n2", "3 2 3 1 2 4 5 5 6\n4", "1\n1"],
    hidden=["7 7 7\n3", "-1 -5 -3\n2", "9 3 2 4 8\n3", "2 1\n1"])

add(id="last-stone", title="Last Stone Weight", skill="Heap", d=1,
    brief="Smash stones together until at most one is left.",
    prompt="Each turn, take the two heaviest stones, x ≤ y, and smash them: if they're equal both are destroyed; otherwise one stone of weight y − x remains. Repeat until at most one stone is left. Return its weight, or 0 if none is left.\nInput: the stone weights.",
    ask=["Which two stones get smashed each turn?", "What should I return if no stones are left?",
         "Can I sort the list again every turn?", "Are the weights whole numbers?"],
    why="Re-sorting every turn works, just slower than a heap, and the weights are whole numbers. Which stones get picked and the no-stone result define the game.",
    cx="O(n)|*O(n log n)|O(n²)|O(n² log n)",
    expl="A max-heap gives the two heaviest in O(log n), and each turn removes at least one stone: O(n log n). Re-sorting every turn would be O(n² log n).",
    hint="Python's heapq is a min-heap: store negative weights to make it act like a max-heap.",
    steps="Put every weight in a max-heap.\nWhile there are 2 or more stones: pop y, then x; if they differ, push y − x.\nReturn the last stone, or 0.",
    py='''
def last_stone_weight(stones):
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        y = -heapq.heappop(heap)
        x = -heapq.heappop(heap)
        if y != x:
            heapq.heappush(heap, -(y - x))
    return -heap[0] if heap else 0
''',
    cpp='''
int lastStoneWeight(const vector<int>& stones) {
    priority_queue<int> heap(stones.begin(), stones.end());
    while (heap.size() > 1) {
        int y = heap.top(); heap.pop();
        int x = heap.top(); heap.pop();
        if (y != x) heap.push(y - x);
    }
    return heap.empty() ? 0 : heap.top();
}
''',
    pyd="print(_out(last_stone_weight(_ints(0))))",
    cppd='auto stones = _ints(0);\ncout << _out(lastStoneWeight(stones)) << "\\n";',
    tests=["2 7 4 1 8 1", "1", "3 3"],
    hidden=["10 4 2 10", "1 3", "5 5 5", "9 3 2 10"])

add(id="task-scheduler", title="Task Scheduler", skill="Greedy", d=2,
    brief="Schedule tasks that need cooldowns, in as little time as possible.",
    prompt="Each letter is a task that takes one time unit. Two runs of the same task must be at least n units apart, and the CPU may sit idle. Tasks can run in any order. Return the fewest time units needed to finish them all.\nInput: line 1 the tasks (letters separated by spaces), line 2 n.",
    ask=["Can the tasks run in any order?", "Is the CPU allowed to sit idle?",
         "Should I print the schedule too?", "Can n be bigger than the number of tasks?"],
    why="Only the length is asked for, and any n works with the same idea. Free ordering and allowed idle time are what make the counting formula work.",
    cx="O(1)|*O(n)|O(n log n)|O(n²)",
    expl="Only the most common task matters. With highest count f and k tasks tied at f, the answer is max(number of tasks, (f − 1) × (n + 1) + k). Counting is one pass: O(n).",
    hint="Build the schedule around the most frequent task: it needs f − 1 gaps of size n.",
    steps="Count each task. f = the highest count; k = how many tasks have count f.\nReturn max(number of tasks, (f − 1) × (n + 1) + k).",
    py='''
def least_interval(tasks, n):
    counts = Counter(tasks)
    f = max(counts.values())
    k = sum(1 for c in counts.values() if c == f)
    return max(len(tasks), (f - 1) * (n + 1) + k)
''',
    cpp='''
int leastInterval(const vector<string>& tasks, int n) {
    unordered_map<string, int> counts;
    int f = 0;
    for (const string& t : tasks) f = max(f, ++counts[t]);
    int k = 0;
    for (auto& [task, c] : counts)
        if (c == f) k++;
    return max((int)tasks.size(), (f - 1) * (n + 1) + k);
}
''',
    pyd="print(_out(least_interval(_words(0), _int(1))))",
    cppd='auto tasks = _words(0);\nint n = _int(1);\ncout << _out(leastInterval(tasks, n)) << "\\n";',
    tests=["A A A B B B\n2", "A C A B D B\n1", "A A A B B B\n0"],
    hidden=["A A A A A A B C D E F G\n2", "A\n5", "A B C D\n3", "A A B B C C\n3"])

add(id="merge-intervals", title="Merge Intervals", skill="Intervals", d=2,
    brief="Merge overlapping time ranges.",
    prompt="Each interval is [start, end]. Merge every overlapping pair and return the result sorted by start. Intervals that only touch, like [1, 4] and [4, 5], count as overlapping.\nInput: one interval per line as \"start end\" (not necessarily sorted). Output: one merged interval per line.",
    ask=["Do intervals that just touch, like [1, 4] and [4, 5], merge?", "Is the input already sorted by start?",
         "Can I sort the intervals in place?", "Can start and end be negative?"],
    why="Sorting in place is your call, and negative numbers work the same. Touching intervals and unsorted input are the two details that change the result.",
    cx="O(n)|*O(n log n)|O(n²)|O(2ⁿ)",
    expl="Sort by start (O(n log n)), then sweep once, either stretching the last merged interval or starting a new one.",
    hint="Sort by start. Then each interval either overlaps the last merged one or starts a new one.",
    steps="Sort by start.\nFor each interval: if it starts at or before the last merged end, stretch that end to the larger one.\nOtherwise add it as a new merged interval.\nReturn the merged list.",
    py='''
def merge(intervals):
    res = []
    for start, end in sorted(intervals):
        if res and start <= res[-1][1]:
            res[-1][1] = max(res[-1][1], end)
        else:
            res.append([start, end])
    return res
''',
    cpp='''
vector<vector<int>> merge(vector<vector<int>> intervals) {
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> res;
    for (auto& iv : intervals) {
        if (!res.empty() && iv[0] <= res.back()[1]) res.back()[1] = max(res.back()[1], iv[1]);
        else res.push_back(iv);
    }
    return res;
}
''',
    pyd="print(_out(merge([_ints(i) for i in range(len(_LINES)) if _words(i)])))",
    cppd='''vector<vector<int>> intervals;
for (size_t i = 0; i < _lines().size(); i++) if (!_words(i).empty()) intervals.push_back(_ints(i));
cout << _out(merge(intervals)) << "\\n";''',
    tests=["1 3\n2 6\n8 10\n15 18", "1 4\n4 5", "5 6"],
    hidden=["1 4\n0 4", "1 4\n2 3", "8 9\n1 2\n3 5\n4 7", "-5 -1\n-3 2\n6 7"])

add(id="insert-interval", title="Insert Interval", skill="Intervals", d=2,
    brief="Add a new time range to a list of ranges that don't overlap.",
    prompt="intervals is sorted by start and has no overlaps. Insert new_interval, merging wherever it overlaps (touching counts as overlapping), and return the sorted result.\nInput: line 1 the new interval \"start end\", then one existing interval per line (maybe none). Output: one interval per line.",
    ask=["Are the existing intervals sorted and non-overlapping?", "If the new interval only touches one, should they merge?",
         "Can I add it at the end and sort again?", "Should I change the list in place?"],
    why="Re-sorting is a slower option you could pick, and in place vs new is up to you. Sorted, non-overlapping input is what allows one pass, and touching decides whether ranges merge.",
    cx="O(1)|O(log n)|*O(n)|O(n log n)",
    expl="One pass: copy the intervals that end before the new one, fold every overlapping one into it, then copy the rest. O(n).",
    hint="Three phases: before the new interval, overlapping it, and after it.",
    steps="Add every interval that ends before the new one starts.\nWhile intervals start at or before the new one ends, widen the new one to cover them.\nAdd the new interval, then everything left.",
    py='''
def insert_interval(intervals, new):
    res = []
    i, n = 0, len(intervals)
    start, end = new
    while i < n and intervals[i][1] < start:
        res.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    res.append([start, end])
    res.extend(intervals[i:])
    return res
''',
    cpp='''
vector<vector<int>> insertInterval(const vector<vector<int>>& intervals, vector<int> nw) {
    vector<vector<int>> res;
    size_t i = 0, n = intervals.size();
    while (i < n && intervals[i][1] < nw[0]) res.push_back(intervals[i++]);
    while (i < n && intervals[i][0] <= nw[1]) {
        nw[0] = min(nw[0], intervals[i][0]);
        nw[1] = max(nw[1], intervals[i][1]);
        i++;
    }
    res.push_back(nw);
    while (i < n) res.push_back(intervals[i++]);
    return res;
}
''',
    pyd="print(_out(insert_interval([_ints(i) for i in range(1, len(_LINES)) if _words(i)], _ints(0))))",
    cppd='''vector<vector<int>> intervals;
for (size_t i = 1; i < _lines().size(); i++) if (!_words(i).empty()) intervals.push_back(_ints(i));
cout << _out(insertInterval(intervals, _ints(0))) << "\\n";''',
    tests=["2 5\n1 3\n6 9", "4 8\n1 2\n3 5\n6 7\n8 10\n12 16", "5 7"],
    hidden=["0 0\n1 5", "6 8\n1 5", "2 3\n1 5", "3 4\n1 2\n5 6"])

add(id="jump-game", title="Jump Game", skill="Greedy", d=2,
    brief="Check whether you can jump from the start of a list to the end.",
    prompt="You start at index 0. nums[i] is the furthest you can jump forward from i; you can jump any distance from 1 up to nums[i]. Return true if you can reach the last index.\nInput: a non-empty list of non-negative integers.",
    ask=["Is nums[i] the exact jump length, or the most I can jump?", "Can I only jump forward?",
         "Should I return the jumps I took?", "Can I use recursion?"],
    why="Recursion is an approach (and slow here), and the brief only asks whether you can. Exact vs maximum jump and forward-only moves define every possible move.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Walk left to right, tracking the furthest index reachable so far. If you ever stand beyond it, you're stuck. One pass: O(n).",
    hint="Keep track of the furthest index you can reach so far.",
    steps="reach = 0.\nFor each i: if i > reach, return false.\nreach = max(reach, i + nums[i]).\nReturn true.",
    py='''
def can_jump(nums):
    reach = 0
    for i, n in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + n)
    return True
''',
    cpp='''
bool canJump(const vector<int>& nums) {
    int reach = 0;
    for (int i = 0; i < (int)nums.size(); i++) {
        if (i > reach) return false;
        reach = max(reach, i + nums[i]);
    }
    return true;
}
''',
    pyd="print(_out(can_jump(_ints(0))))",
    cppd='auto nums = _ints(0);\ncout << _out(canJump(nums)) << "\\n";',
    tests=["2 3 1 1 4", "3 2 1 0 4", "0"],
    hidden=["1 0 1", "2 0 0", "1 1 1 1", "5 0 0 0 0 0 1"])

add(id="jump-game-ii", title="Jump Game II", skill="Greedy", d=2,
    brief="Find the fewest jumps from the start of a list to the end.",
    prompt="You start at index 0, and nums[i] is the furthest you can jump forward from i. The last index can always be reached. Return the fewest jumps needed to get there.\nInput: a non-empty list of non-negative integers.",
    ask=["Can the last index always be reached?", "Do I count jumps, or the positions I land on?",
         "Should I list the path I take?", "Can I use dynamic programming?"],
    why="The brief asks for a count, and DP is one (slower) approach. Guaranteed reachability removes an edge case, and counting jumps rather than positions changes the answer by one.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Think in layers: the indexes reachable in j jumps form a window, and the furthest reach from that window is the next one. Counting windows until the end is O(n).",
    hint="Think in layers: everything reachable in 1 jump, then in 2, and so on.",
    steps="jumps = 0, end = 0, far = 0.\nFor i from 0 to n − 2: far = max(far, i + nums[i]).\nIf i == end: jumps += 1; end = far.\nReturn jumps.",
    py='''
def jump(nums):
    jumps = end = far = 0
    for i in range(len(nums) - 1):
        far = max(far, i + nums[i])
        if i == end:
            jumps += 1
            end = far
    return jumps
''',
    cpp='''
int jump(const vector<int>& nums) {
    int jumps = 0, end = 0, far = 0;
    for (int i = 0; i + 1 < (int)nums.size(); i++) {
        far = max(far, i + nums[i]);
        if (i == end) {
            jumps++;
            end = far;
        }
    }
    return jumps;
}
''',
    pyd="print(_out(jump(_ints(0))))",
    cppd='auto nums = _ints(0);\ncout << _out(jump(nums)) << "\\n";',
    tests=["2 3 1 1 4", "2 3 0 1 4", "0"],
    hidden=["1 1 1 1", "5 1 1 1 1 1", "1 2", "1 2 1 1 1"])

add(id="gas-station", title="Gas Station", skill="Greedy", d=2,
    brief="Find where to start a road trip around a ring of gas stations.",
    prompt="Stations sit in a circle. At station i you collect gas[i] fuel, and driving on to station i + 1 costs cost[i]. You start with an empty tank. Return the index you can start from to drive all the way around once, or -1 if no start works. If an answer exists, it is unique.\nInput: line 1 gas, line 2 cost.",
    ask=["Do I start with an empty tank?", "If there is an answer, is it the only one?",
         "Should I simulate a trip from every station?", "Should I print the fuel at each stop?"],
    why="Simulating from every station works but is the slow approach, and printing breaks the output. The empty tank and the unique answer are what make the one-pass trick valid.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="If total gas is less than total cost, it's impossible. Otherwise run a tank from the start; whenever it drops below zero, no station so far can work, so start fresh at the next one. One pass: O(n).",
    hint="If you run out of fuel between stations a and b, no station from a to b can be the start.",
    steps="If sum(gas) < sum(cost), return -1.\ntank = 0, start = 0.\nFor each i: tank += gas[i] − cost[i]; if tank < 0, start = i + 1 and tank = 0.\nReturn start.",
    py='''
def can_complete_circuit(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start
''',
    cpp='''
int canCompleteCircuit(const vector<int>& gas, const vector<int>& cost) {
    long long total = 0;
    for (size_t i = 0; i < gas.size(); i++) total += gas[i] - cost[i];
    if (total < 0) return -1;
    int tank = 0, start = 0;
    for (int i = 0; i < (int)gas.size(); i++) {
        tank += gas[i] - cost[i];
        if (tank < 0) {
            start = i + 1;
            tank = 0;
        }
    }
    return start;
}
''',
    pyd="print(_out(can_complete_circuit(_ints(0), _ints(1))))",
    cppd='auto gas = _ints(0), cost = _ints(1);\ncout << _out(canCompleteCircuit(gas, cost)) << "\\n";',
    tests=["1 2 3 4 5\n3 4 5 1 2", "2 3 4\n3 4 3", "5\n4"],
    hidden=["3 1 1\n1 2 2", "1 1 3\n2 2 1", "4 5 2 6 5 3\n3 2 7 3 2 9", "2 2 5\n3 4 1"])

add(id="detect-squares", title="Detect Squares", skill="Design", d=2,
    brief="Count the squares that can be made from points as they're added.",
    prompt="Implement DetectSquares with add(x, y), which stores a point (duplicates allowed and counted separately), and count(x, y), which returns how many ways you can pick three stored points that form, together with (x, y), a square with positive area and sides parallel to the axes.\nInput: one operation per line, like \"add 3 10\" or \"count 11 10\". The driver prints each count.",
    ask=["If the same point is added twice, does it count twice?", "Do the squares have to line up with the x and y axes?",
         "Can I store the points in a list?", "Can coordinates be negative?"],
    why="A list is your choice (a count per point is faster), and negative coordinates work the same. Duplicates multiply the count, and axis-aligned squares are what make the diagonal trick work.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Store a count for each point. For count(x, y), try each stored point as the corner diagonally opposite (same distance in x and y, not zero) and multiply the counts of the other two corners. O(n) per count over n distinct points.",
    hint="Try each stored point as the corner diagonally opposite (x, y). The other two corners are then fixed.",
    steps="Keep counts[(x, y)].\ncount(x, y): for each stored point (px, py) with count c: if |px − x| == |py − y| and it isn't 0,\nadd c × counts[(x, py)] × counts[(px, y)].\nReturn the total.",
    py='''
class DetectSquares:
    def __init__(self):
        self.counts = Counter()

    def add(self, x, y):
        self.counts[(x, y)] += 1

    def count(self, x, y):
        total = 0
        for (px, py), c in list(self.counts.items()):
            if abs(px - x) == abs(py - y) != 0:
                total += c * self.counts[(x, py)] * self.counts[(px, y)]
        return total
''',
    py_starter_code='''class DetectSquares:
    def __init__(self):
        # your code here
        pass

    def add(self, x, y):
        # your code here
        pass

    def count(self, x, y):
        # your code here
        pass
''',
    cpp='''
class DetectSquares {
public:
    void add(int x, int y) {
        counts[{x, y}]++;
    }

    int count(int x, int y) {
        int total = 0;
        for (auto& [p, c] : counts) {
            int px = p.first, py = p.second;
            if (px != x && abs(px - x) == abs(py - y))
                total += c * get(x, py) * get(px, y);
        }
        return total;
    }

private:
    map<pair<int, int>, int> counts;

    int get(int x, int y) {
        auto it = counts.find({x, y});
        return it == counts.end() ? 0 : it->second;
    }
};
''',
    cpp_starter_code='''class DetectSquares {
public:
    void add(int x, int y) {
        // your code here
    }

    int count(int x, int y) {
        // your code here
        return 0;
    }
};
''',
    pyd=ops_driver_py("DetectSquares", '''    if w[0] == 'add':
        obj.add(int(w[1]), int(w[2]))
    else:
        out.append(_out(obj.count(int(w[1]), int(w[2]))))'''),
    cppd='''DetectSquares d;
for (size_t i = 0; i < _lines().size(); i++) {
    auto w = _words(i);
    if (w.empty()) continue;
    if (w[0] == "add") d.add(stoi(w[1]), stoi(w[2]));
    else cout << d.count(stoi(w[1]), stoi(w[2])) << "\\n";
}''',
    tests=["add 3 10\nadd 11 2\nadd 3 2\ncount 11 10\ncount 14 8\nadd 11 2\ncount 11 10",
           "add 0 0\nadd 1 1\nadd 0 1\ncount 1 0", "count 5 5"],
    hidden=["add 0 0\nadd 0 0\nadd 2 0\nadd 0 2\ncount 2 2",
            "add 1 1\nadd 1 3\nadd 3 1\nadd 3 3\nadd 5 1\nadd 5 3\ncount 1 1\ncount 3 3",
            "add -1 -1\nadd -1 1\nadd 1 -1\ncount 1 1\ncount 1 -1"])

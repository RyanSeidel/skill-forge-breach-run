"""Graphs and grids."""
from algo_lib import add

add(id="num-islands", title="Number of Islands", skill="Graphs", d=2,
    brief="Count the islands on a map.",
    prompt="The grid holds '1' for land and '0' for water. An island is land joined up, down, left or right (not diagonally), and everything outside the grid is water. Return how many islands there are.\nInput: one grid row per line, like 11000.",
    ask=["Do diagonal neighbours count as connected?", "Is everything outside the grid water?",
         "Can I change the grid while I search?", "Should I use BFS or DFS?"],
    why="Changing the grid and BFS vs DFS are your choices. Diagonals and what lies beyond the edge decide which cells belong to the same island.",
    cx="O(1)|O(m + n)|*O(m·n)|O((m·n)²)",
    expl="Scan every cell; each new land cell starts a flood fill that sinks its whole island. Every cell is visited a constant number of times: O(m·n).",
    hint="When you find land, count it, then sink the whole island so you don't count it again.",
    steps="count = 0.\nFor every cell that is '1': count += 1, then flood-fill from it, turning the connected land into '0'.\nReturn count.",
    py='''
def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                grid[r][c] = '0'
                stack = [(r, c)]
                while stack:
                    i, j = stack.pop()
                    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ni, nj = i + di, j + dj
                        if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == '1':
                            grid[ni][nj] = '0'
                            stack.append((ni, nj))
    return count
''',
    cpp='''
int numIslands(vector<vector<char>>& grid) {
    int rows = (int)grid.size(), cols = (int)grid[0].size(), count = 0;
    int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != '1') continue;
            count++;
            grid[r][c] = '0';
            vector<pair<int, int>> st = {{r, c}};
            while (!st.empty()) {
                auto [i, j] = st.back();
                st.pop_back();
                for (int k = 0; k < 4; k++) {
                    int ni = i + dr[k], nj = j + dc[k];
                    if (ni >= 0 && ni < rows && nj >= 0 && nj < cols && grid[ni][nj] == '1') {
                        grid[ni][nj] = '0';
                        st.push_back({ni, nj});
                    }
                }
            }
        }
    }
    return count;
}
''',
    pyd="print(_out(num_islands(_cgrid(0))))",
    cppd='auto grid = _cgrid(0);\ncout << _out(numIslands(grid)) << "\\n";',
    tests=["11110\n11010\n11000\n00000", "11000\n11000\n00100\n00011", "0"],
    hidden=["1", "101\n010\n101", "111\n101\n111", "10001\n00000\n10101"])

add(id="max-area-island", title="Max Area of Island", skill="Graphs", d=2,
    brief="Find the biggest island on a map.",
    prompt="The grid holds 1 for land and 0 for water. An island is land joined up, down, left or right. Return the number of cells in the largest island, or 0 if there's no land.\nInput: one grid row per line, numbers separated by spaces.",
    ask=["Do diagonal cells count as connected?", "What if there's no land at all?",
         "Can I mark visited cells in the grid itself?", "Should I return where the island is?"],
    why="Marking the grid is your choice, and the brief asks only for the size. Diagonals decide the islands' shapes, and no land is the edge case.",
    cx="O(1)|O(m + n)|*O(m·n)|O((m·n)²)",
    expl="Flood-fill each island once, counting cells as you go, and keep the biggest count. Every cell is handled once: O(m·n).",
    hint="Just like counting islands, but count the cells in each one.",
    steps="best = 0.\nFor every land cell: flood-fill it, counting and sinking cells as you go.\nbest = max(best, that count).\nReturn best.",
    py='''
def max_area_of_island(grid):
    rows, cols = len(grid), len(grid[0])
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1:
                continue
            grid[r][c] = 0
            stack, size = [(r, c)], 0
            while stack:
                i, j = stack.pop()
                size += 1
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ni, nj = i + di, j + dj
                    if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == 1:
                        grid[ni][nj] = 0
                        stack.append((ni, nj))
            best = max(best, size)
    return best
''',
    cpp='''
int maxAreaOfIsland(vector<vector<int>>& grid) {
    int rows = (int)grid.size(), cols = (int)grid[0].size(), best = 0;
    int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != 1) continue;
            grid[r][c] = 0;
            vector<pair<int, int>> st = {{r, c}};
            int size = 0;
            while (!st.empty()) {
                auto [i, j] = st.back();
                st.pop_back();
                size++;
                for (int k = 0; k < 4; k++) {
                    int ni = i + dr[k], nj = j + dc[k];
                    if (ni >= 0 && ni < rows && nj >= 0 && nj < cols && grid[ni][nj] == 1) {
                        grid[ni][nj] = 0;
                        st.push_back({ni, nj});
                    }
                }
            }
            best = max(best, size);
        }
    }
    return best;
}
''',
    pyd="print(_out(max_area_of_island(_grid(0))))",
    cppd='auto grid = _grid(0);\ncout << _out(maxAreaOfIsland(grid)) << "\\n";',
    tests=["0 0 1 0 0 0 0 1 0 0 0 0 0\n0 0 0 0 0 0 0 1 1 1 0 0 0\n0 1 1 0 1 0 0 0 0 0 0 0 0\n0 1 0 0 1 1 0 0 1 0 1 0 0\n0 1 0 0 1 1 0 0 1 1 1 0 0\n0 0 0 0 0 0 0 0 0 0 1 0 0\n0 0 0 0 0 0 0 1 1 1 0 0 0\n0 0 0 0 0 0 0 1 1 0 0 0 0",
           "0 0 0", "1"],
    hidden=["1 1\n1 0", "1 0 1\n0 1 0\n1 0 1", "1 1 0 1\n0 1 1 1\n1 0 0 0"])

add(id="surrounded-regions", title="Surrounded Regions", skill="Graphs", d=2,
    brief="Capture every region of O's that is completely surrounded by X's.",
    prompt="The board holds 'X' and 'O'. Flip every 'O' to 'X', except regions connected (up, down, left or right) to an 'O' on the border: those stay. Change the board in place.\nInput: one row per line, like XOXX. Output: the board after flipping.",
    ask=["Do O's on the border stay, along with everything connected to them?", "Does connected only mean up, down, left and right?",
         "Should I return a new board instead?", "Will the board always be square?"],
    why="A new board isn't what's asked (it's in place), and the shape doesn't matter. The border rule and what counts as connected decide which O's survive.",
    cx="O(1)|O(m + n)|*O(m·n)|O((m·n)²)",
    expl="Flood-fill from every border 'O' and mark those cells safe. Then flip every other 'O' and restore the safe ones. Each cell is visited a constant number of times: O(m·n).",
    hint="Work backwards: first find the O's that can't be captured, the ones linked to the border.",
    steps="From every 'O' on the border, flood-fill and mark the cells 'S' (safe).\nThen scan the board: 'S' becomes 'O', and everything else becomes 'X'.",
    py='''
def capture_regions(board):
    rows, cols = len(board), len(board[0])
    stack = [(r, c) for r in range(rows) for c in range(cols)
             if (r in (0, rows - 1) or c in (0, cols - 1)) and board[r][c] == 'O']
    while stack:
        r, c = stack.pop()
        if 0 <= r < rows and 0 <= c < cols and board[r][c] == 'O':
            board[r][c] = 'S'
            stack.extend(((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)))
    for r in range(rows):
        for c in range(cols):
            board[r][c] = 'O' if board[r][c] == 'S' else 'X'
''',
    cpp='''
void captureRegions(vector<vector<char>>& board) {
    int rows = (int)board.size(), cols = (int)board[0].size();
    vector<pair<int, int>> st;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++)
            if ((r == 0 || r == rows - 1 || c == 0 || c == cols - 1) && board[r][c] == 'O') st.push_back({r, c});
    while (!st.empty()) {
        auto [r, c] = st.back();
        st.pop_back();
        if (r < 0 || r >= rows || c < 0 || c >= cols || board[r][c] != 'O') continue;
        board[r][c] = 'S';
        st.push_back({r + 1, c});
        st.push_back({r - 1, c});
        st.push_back({r, c + 1});
        st.push_back({r, c - 1});
    }
    for (auto& row : board)
        for (char& ch : row) ch = ch == 'S' ? 'O' : 'X';
}
''',
    pyd="board = _cgrid(0)\ncapture_regions(board)\nprint('\\n'.join(''.join(r) for r in board))",
    cppd='auto board = _cgrid(0);\ncaptureRegions(board);\nfor (auto& row : board) cout << string(row.begin(), row.end()) << "\\n";',
    tests=["XXXX\nXOOX\nXXOX\nXOXX", "X", "OOO\nOXO\nOOO"],
    hidden=["XXX\nXOX\nXXX", "XOX\nXOX\nXXX", "XXXXX\nXOOXX\nXXOOX\nXOXXX\nXXXXO"])

add(id="rotting-oranges", title="Rotting Oranges", skill="Graphs", d=2,
    brief="Work out how long it takes rot to spread to every orange.",
    prompt="In the grid, 0 is empty, 1 is a fresh orange and 2 is a rotten one. Every minute, each rotten orange rots the fresh oranges directly up, down, left and right of it. Return the minutes until no fresh orange is left, or -1 if some can never rot.\nInput: one grid row per line, numbers separated by spaces.",
    ask=["Does rot spread diagonally?", "What should I return if some oranges can never rot?",
         "Can I change the grid as oranges rot?", "Should I print the grid each minute?"],
    why="Changing the grid is your call, and printing breaks the output. Diagonal spread and the impossible case decide the answer.",
    cx="O(1)|O(m + n)|*O(m·n)|O((m·n)²)",
    expl="Multi-source BFS: put every rotten orange in the queue at the start and spread one layer per minute. Each cell enters the queue at most once: O(m·n).",
    hint="Start with every rotten orange in the queue together, then spread one layer per minute.",
    steps="Queue every rotten orange; count the fresh ones.\nWhile the queue isn't empty and fresh oranges remain: process one layer, rotting fresh neighbours and queueing them; minutes += 1.\nReturn minutes if no fresh oranges are left, else -1.",
    py='''
def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 2)
    fresh = sum(row.count(1) for row in grid)
    minutes = 0
    while q and fresh:
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
        minutes += 1
    return minutes if fresh == 0 else -1
''',
    cpp='''
int orangesRotting(vector<vector<int>>& grid) {
    int rows = (int)grid.size(), cols = (int)grid[0].size(), fresh = 0, minutes = 0;
    queue<pair<int, int>> q;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] == 2) q.push({r, c});
            if (grid[r][c] == 1) fresh++;
        }
    int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
    while (!q.empty() && fresh > 0) {
        for (int n = (int)q.size(); n > 0; n--) {
            auto [r, c] = q.front();
            q.pop();
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] == 1) {
                    grid[nr][nc] = 2;
                    fresh--;
                    q.push({nr, nc});
                }
            }
        }
        minutes++;
    }
    return fresh == 0 ? minutes : -1;
}
''',
    pyd="print(_out(oranges_rotting(_grid(0))))",
    cppd='auto grid = _grid(0);\ncout << _out(orangesRotting(grid)) << "\\n";',
    tests=["2 1 1\n1 1 0\n0 1 1", "2 1 1\n0 1 1\n1 0 1", "0 2"],
    hidden=["0", "1", "2 2\n1 1", "2 1 1 1 1\n0 0 0 0 1\n1 1 1 0 1\n1 0 1 1 1"])

add(id="clone-graph", title="Clone Graph", skill="Graphs", d=2,
    brief="Make a deep copy of a connected graph.",
    prompt="Each Node has val and a list of neighbors. The graph is undirected and connected, with node values 1 to n. Given node 1, return a deep copy: new nodes with the same values and connections, sharing nothing with the original.\nInput: line i lists the neighbours of node i ('-' for none); no lines means an empty graph.",
    ask=["Can the graph contain cycles?", "Must the copy share no nodes with the original?",
         "Should I use BFS or DFS?", "Should the neighbours come out sorted?"],
    why="BFS or DFS is your choice, and neighbour order simply follows the original. Cycles are why you must remember copied nodes, and 'shares nothing' is what makes it a deep copy.",
    cx="O(1)|O(V)|*O(V + E)|O(V·E)",
    expl="Walk the graph once with a dictionary from original node to copy. Every node is copied once and every edge followed once: O(V + E).",
    hint="Keep a dictionary from each original node to its copy, so a cycle never makes you copy a node twice.",
    steps="If node is None, return None.\ncopies = {node: Node(node.val)}; queue = [node].\nPop a node; for each neighbour, create its copy if needed (and queue it), then add that copy to the current copy's neighbours.\nReturn copies[node].",
    py_extra='''
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
''',
    cpp_extra='''
struct Node {
    int val;
    vector<Node*> neighbors;
    Node(int x) : val(x) {}
};
''',
    note_py="# A Node has .val and .neighbors (a list of Nodes)", note_cpp="// struct Node { int val; vector<Node*> neighbors; };",
    py='''
def clone_graph(node):
    if not node:
        return None
    copies = {node: Node(node.val)}
    q = deque([node])
    while q:
        cur = q.popleft()
        for nb in cur.neighbors:
            if nb not in copies:
                copies[nb] = Node(nb.val)
                q.append(nb)
            copies[cur].neighbors.append(copies[nb])
    return copies[node]
''',
    cpp='''
Node* cloneGraph(Node* node) {
    if (!node) return nullptr;
    unordered_map<Node*, Node*> copies;
    copies[node] = new Node(node->val);
    queue<Node*> q;
    q.push(node);
    while (!q.empty()) {
        Node* cur = q.front();
        q.pop();
        for (Node* nb : cur->neighbors) {
            if (!copies.count(nb)) {
                copies[nb] = new Node(nb->val);
                q.push(nb);
            }
            copies[cur]->neighbors.push_back(copies[nb]);
        }
    }
    return copies[node];
}
''',
    pyd='''
rows = [[] if _words(i)[0] == '-' else _ints(i) for i in range(len(_LINES)) if _words(i)]
nodes = [Node(i + 1) for i in range(len(rows))]
for i, r in enumerate(rows):
    nodes[i].neighbors = [nodes[v - 1] for v in r]
old = set(map(id, nodes))
copy = clone_graph(nodes[0] if nodes else None)
if copy is None:
    print('empty')
else:
    seen = {id(copy): copy}
    q = deque([copy])
    shared = id(copy) in old
    while q:
        cur = q.popleft()
        for nb in cur.neighbors:
            shared = shared or id(nb) in old
            if id(nb) not in seen:
                seen[id(nb)] = nb
                q.append(nb)
    if shared:
        print('the copy shares nodes with the original')
    else:
        for n in sorted(seen.values(), key=lambda n: n.val):
            print(f"{n.val}: " + ' '.join(str(x.val) for x in n.neighbors))
''',
    cppd='''vector<vector<int>> rows;
for (size_t i = 0; i < _lines().size(); i++) {
    auto w = _words(i);
    if (w.empty()) continue;
    rows.push_back(w[0] == "-" ? vector<int>{} : _ints(i));
}
vector<Node*> nodes;
for (size_t i = 0; i < rows.size(); i++) nodes.push_back(new Node((int)i + 1));
for (size_t i = 0; i < rows.size(); i++)
    for (int v : rows[i]) nodes[i]->neighbors.push_back(nodes[v - 1]);
unordered_set<Node*> old(nodes.begin(), nodes.end());
Node* copy = cloneGraph(nodes.empty() ? nullptr : nodes[0]);
if (!copy) {
    cout << "empty\\n";
} else {
    map<int, Node*> byVal;
    unordered_set<Node*> seen = {copy};
    queue<Node*> q;
    q.push(copy);
    bool shared = old.count(copy) > 0;
    while (!q.empty()) {
        Node* cur = q.front();
        q.pop();
        byVal[cur->val] = cur;
        for (Node* nb : cur->neighbors) {
            if (old.count(nb)) shared = true;
            if (seen.insert(nb).second) q.push(nb);
        }
    }
    if (shared) {
        cout << "the copy shares nodes with the original\\n";
    } else {
        for (auto& [v, n] : byVal) {
            cout << v << ":";
            for (Node* x : n->neighbors) cout << " " << x->val;
            cout << "\\n";
        }
    }
}''',
    tests=["2 4\n1 3\n2 4\n1 3", "-", ""],
    hidden=["2\n1", "2 3\n1 3\n1 2", "2\n1 3\n2 4\n3"])

add(id="course-schedule", title="Course Schedule", skill="Graphs", d=2,
    brief="Check whether you can finish every course, given their prerequisites.",
    prompt="There are n courses numbered 0 to n − 1. Each pair \"a b\" means you must take b before a. Return true if you can finish every course.\nInput: line 1 n, then one pair \"a b\" per line.",
    ask=["Does \"a b\" mean b must come before a?", "Can the prerequisites loop back on each other?",
         "Can I take several courses at the same time?", "Should I return the order I'd take them in?"],
    why="Taking courses together doesn't change whether it's possible, and only true/false is asked. Which way a pair points, and whether loops can happen, are exactly what decide the answer.",
    cx="O(1)|O(V)|*O(V + E)|O(V·E)",
    expl="It's possible exactly when the prerequisite graph has no cycle. Kahn's algorithm keeps taking a course with no unmet prerequisites; if every course gets taken there's no cycle. O(V + E).",
    hint="Count each course's unmet prerequisites. Start with the courses that have none.",
    steps="Build edges b → a and count each course's prerequisites.\nQueue the courses with 0.\nPop one, count it as taken, and lower its followers' counts, queueing any that reach 0.\nReturn taken == n.",
    py='''
def can_finish(n, pairs):
    graph = [[] for _ in range(n)]
    need = [0] * n
    for a, b in pairs:
        graph[b].append(a)
        need[a] += 1
    q = deque(i for i in range(n) if need[i] == 0)
    taken = 0
    while q:
        c = q.popleft()
        taken += 1
        for nxt in graph[c]:
            need[nxt] -= 1
            if need[nxt] == 0:
                q.append(nxt)
    return taken == n
''',
    cpp='''
bool canFinish(int n, const vector<vector<int>>& pairs) {
    vector<vector<int>> graph(n);
    vector<int> need(n, 0);
    for (auto& p : pairs) {
        graph[p[1]].push_back(p[0]);
        need[p[0]]++;
    }
    queue<int> q;
    for (int i = 0; i < n; i++)
        if (need[i] == 0) q.push(i);
    int taken = 0;
    while (!q.empty()) {
        int c = q.front();
        q.pop();
        taken++;
        for (int nxt : graph[c])
            if (--need[nxt] == 0) q.push(nxt);
    }
    return taken == n;
}
''',
    pyd="print(_out(can_finish(_int(0), [_ints(i) for i in range(1, len(_LINES)) if _words(i)])))",
    cppd='''vector<vector<int>> pairs;
for (size_t i = 1; i < _lines().size(); i++) if (!_words(i).empty()) pairs.push_back(_ints(i));
cout << _out(canFinish(_int(0), pairs)) << "\\n";''',
    tests=["2\n1 0", "2\n1 0\n0 1", "1"],
    hidden=["3\n1 0\n2 1", "3\n1 0\n2 1\n0 2", "4\n1 0\n2 0\n3 1\n3 2", "2\n0 0"])

add(id="course-schedule-ii", title="Course Schedule II", skill="Graphs", d=2,
    brief="Find an order to take courses so that every prerequisite comes first.",
    prompt="There are n courses numbered 0 to n − 1, and each pair \"a b\" means b must come before a. Return any order that takes every course, or an empty list if it's impossible. The driver checks that your order is valid.\nInput: line 1 n, then one pair \"a b\" per line.",
    ask=["If several orders work, can I return any of them?", "What should I return if it's impossible?",
         "Should I use BFS or DFS?", "Can a course have more than one prerequisite?"],
    why="BFS or DFS is your choice, and any number of prerequisites works the same way. Whether any valid order is accepted, and what to return when none exists, define the output.",
    cx="O(1)|O(V)|*O(V + E)|O(V·E)",
    expl="Topological sort with Kahn's algorithm: keep taking a course whose prerequisites are all done. If fewer than n courses come out, there's a cycle. O(V + E).",
    hint="Same as Course Schedule, but record the order courses come out of the queue.",
    steps="Build the graph and prerequisite counts.\nQueue every course with 0.\nPop one, add it to the order, and lower its followers' counts, queueing any that reach 0.\nReturn the order if it has n courses, else an empty list.",
    py='''
def find_order(n, pairs):
    graph = [[] for _ in range(n)]
    need = [0] * n
    for a, b in pairs:
        graph[b].append(a)
        need[a] += 1
    q = deque(i for i in range(n) if need[i] == 0)
    order = []
    while q:
        c = q.popleft()
        order.append(c)
        for nxt in graph[c]:
            need[nxt] -= 1
            if need[nxt] == 0:
                q.append(nxt)
    return order if len(order) == n else []
''',
    cpp='''
vector<int> findOrder(int n, const vector<vector<int>>& pairs) {
    vector<vector<int>> graph(n);
    vector<int> need(n, 0), order;
    for (auto& p : pairs) {
        graph[p[1]].push_back(p[0]);
        need[p[0]]++;
    }
    queue<int> q;
    for (int i = 0; i < n; i++)
        if (need[i] == 0) q.push(i);
    while (!q.empty()) {
        int c = q.front();
        q.pop();
        order.push_back(c);
        for (int nxt : graph[c])
            if (--need[nxt] == 0) q.push(nxt);
    }
    if ((int)order.size() != n) order.clear();
    return order;
}
''',
    pyd='''
n = _int(0)
pairs = [_ints(i) for i in range(1, len(_LINES)) if _words(i)]
order = find_order(n, pairs)
if not order:
    print('impossible')
else:
    pos = {c: i for i, c in enumerate(order)}
    ok = sorted(order) == list(range(n)) and all(pos[b] < pos[a] for a, b in pairs)
    print('valid order' if ok else 'invalid order: ' + _out(order))
''',
    cppd='''int n = _int(0);
vector<vector<int>> pairs;
for (size_t i = 1; i < _lines().size(); i++) if (!_words(i).empty()) pairs.push_back(_ints(i));
vector<int> order = findOrder(n, pairs);
if (order.empty()) {
    cout << "impossible\\n";
} else {
    vector<int> all(n);
    iota(all.begin(), all.end(), 0);
    bool ok = _sorted(order) == all;
    if (ok) {
        vector<int> pos(n);
        for (int i = 0; i < n; i++) pos[order[i]] = i;
        for (auto& p : pairs)
            if (pos[p[1]] >= pos[p[0]]) ok = false;
    }
    cout << (ok ? string("valid order") : "invalid order: " + _out(order)) << "\\n";
}''',
    tests=["2\n1 0", "4\n1 0\n2 0\n3 1\n3 2", "2\n0 1\n1 0"],
    hidden=["1", "3\n0 1\n1 2\n2 0", "3\n2 1", "5\n1 0\n2 1\n3 2\n4 3"])

add(id="redundant-connection", title="Redundant Connection", skill="Union-find", d=2,
    brief="Find the extra edge that turned a tree into a graph with a loop.",
    prompt="The graph started as a tree with n nodes (labelled 1 to n), then one extra undirected edge was added. Return an edge you can remove to leave a tree; if several would work, return the one that appears last in the input.\nInput: one edge \"a b\" per line.",
    ask=["If several edges could be removed, which one do you want?", "Are the edges undirected?",
         "Can I use union-find?", "Will the nodes be labelled from 1?"],
    why="Union-find is a tool you choose, and the labels are always 1 to n. The tie-break rule picks the answer, and undirected edges decide how you spot the loop.",
    cx="O(n)|*O(n·α(n))|O(n log n)|O(n²)",
    expl="Union-find: add edges one at a time; the first edge whose ends are already connected closes the loop, and it's also the last such edge in the input. With path compression each step is nearly O(1): O(n·α(n)), where α grows so slowly it's effectively constant.",
    hint="Add the edges one at a time. Which edge joins two nodes that are already connected?",
    steps="parent[i] = i for every node.\nfind(x): follow parents to the root, shortening the path.\nFor each edge (a, b): if find(a) == find(b), return it; otherwise join the two roots.",
    py='''
def find_redundant(edges):
    parent = list(range(len(edges) + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra == rb:
            return [a, b]
        parent[ra] = rb
    return []
''',
    cpp='''
int findRoot(vector<int>& parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

vector<int> findRedundant(const vector<vector<int>>& edges) {
    vector<int> parent(edges.size() + 1);
    iota(parent.begin(), parent.end(), 0);
    for (auto& e : edges) {
        int ra = findRoot(parent, e[0]), rb = findRoot(parent, e[1]);
        if (ra == rb) return e;
        parent[ra] = rb;
    }
    return {};
}
''',
    pyd="print(_out(find_redundant([_ints(i) for i in range(len(_LINES)) if _words(i)])))",
    cppd='''vector<vector<int>> edges;
for (size_t i = 0; i < _lines().size(); i++) if (!_words(i).empty()) edges.push_back(_ints(i));
cout << _out(findRedundant(edges)) << "\\n";''',
    tests=["1 2\n1 3\n2 3", "1 2\n2 3\n3 4\n1 4\n1 5", "1 2\n2 1"],
    hidden=["3 4\n1 2\n2 4\n3 5\n2 5", "1 4\n3 4\n1 3\n1 2\n4 5", "2 3\n1 2\n1 3"])

add(id="min-cost-connect", title="Min Cost to Connect All Points", skill="Graphs", d=2,
    brief="Connect points on a map using the least total cable.",
    prompt="Each line is a point on a plane. Connecting two points costs their Manhattan distance, |x1 − x2| + |y1 − y2|. Return the smallest total cost so every point can reach every other, directly or through other points.\nInput: one point \"x y\" per line.",
    ask=["Is the cost the Manhattan distance, not the straight-line one?", "Can points connect through other points?",
         "Can I use Prim's or Kruskal's algorithm?", "Will the coordinates be whole numbers?"],
    why="Prim's or Kruskal's is your pick, and the coordinates are whole numbers. The distance rule sets every cost, and connecting through other points is what makes this a spanning tree.",
    cx="O(n)|O(n log n)|*O(n²)|O(n³)",
    expl="Prim's algorithm on the complete graph: keep each unconnected point's cheapest link to the tree and add the cheapest point each round. n rounds × n updates = O(n²), which suits a graph where every pair is connected.",
    hint="This is a minimum spanning tree. Grow it from one point, always adding the closest point not yet connected.",
    steps="dist[i] = infinity; dist[0] = 0; total = 0.\nRepeat n times: take the unconnected point with the smallest dist, add that dist to total, and mark it connected.\nUpdate every other unconnected point's dist with its distance to the new point.\nReturn total.",
    py='''
def min_cost_connect(points):
    n = len(points)
    dist = [float('inf')] * n
    dist[0] = 0
    used = [False] * n
    total = 0
    for _ in range(n):
        u = min((d, i) for i, d in enumerate(dist) if not used[i])[1]
        used[u] = True
        total += dist[u]
        for v in range(n):
            if not used[v]:
                d = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1])
                dist[v] = min(dist[v], d)
    return total
''',
    cpp='''
int minCostConnect(const vector<vector<int>>& points) {
    int n = (int)points.size(), total = 0;
    vector<int> dist(n, INT_MAX);
    vector<bool> used(n, false);
    dist[0] = 0;
    for (int round = 0; round < n; round++) {
        int u = -1;
        for (int i = 0; i < n; i++)
            if (!used[i] && (u == -1 || dist[i] < dist[u])) u = i;
        used[u] = true;
        total += dist[u];
        for (int v = 0; v < n; v++) {
            if (used[v]) continue;
            int d = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1]);
            dist[v] = min(dist[v], d);
        }
    }
    return total;
}
''',
    pyd="print(_out(min_cost_connect([_ints(i) for i in range(len(_LINES)) if _words(i)])))",
    cppd='''vector<vector<int>> points;
for (size_t i = 0; i < _lines().size(); i++) if (!_words(i).empty()) points.push_back(_ints(i));
cout << _out(minCostConnect(points)) << "\\n";''',
    tests=["0 0\n2 2\n3 10\n5 2\n7 0", "3 12\n-2 5\n-4 1", "0 0"],
    hidden=["0 0\n1 1\n1 0\n-1 1", "-1000000 -1000000\n1000000 1000000", "2 -3\n-17 -8\n13 8\n-17 -15"])

add(id="network-delay", title="Network Delay Time", skill="Graphs", d=2,
    brief="Work out how long a signal takes to reach every computer in a network.",
    prompt="There are n nodes labelled 1 to n. Each link \"u v w\" is one-way: a signal takes w time (always positive) to get from u to v. A signal starts at node k. Return the time until every node has received it, or -1 if some node never does.\nInput: line 1 n and k, then one link \"u v w\" per line.",
    ask=["Are the links one-way?", "What should I return if some node never gets the signal?",
         "Can I use Dijkstra's algorithm?", "Should I print the route the signal takes?"],
    why="Dijkstra's is the tool you'd choose, and only the time is asked for. One-way links decide where the signal can travel, and unreachable nodes need the -1.",
    cx="O(V)|O(E)|*O(E log V)|O(V·E)",
    expl="Dijkstra's algorithm with a min-heap finds each node's earliest arrival time; the answer is the latest of those. O(E log V).",
    hint="Find the shortest time from k to every node (Dijkstra). The answer is the largest of those times.",
    steps="Build the adjacency list.\nheap = [(0, k)]; dist = {}.\nPop the smallest time; skip nodes already settled; otherwise record dist[node].\nPush each neighbour with time + w.\nIf every node is settled, return the largest time, else -1.",
    py='''
def network_delay(n, k, links):
    graph = defaultdict(list)
    for u, v, w in links:
        graph[u].append((v, w))
    dist = {}
    heap = [(0, k)]
    while heap:
        t, node = heapq.heappop(heap)
        if node in dist:
            continue
        dist[node] = t
        for v, w in graph[node]:
            if v not in dist:
                heapq.heappush(heap, (t + w, v))
    return max(dist.values()) if len(dist) == n else -1
''',
    cpp='''
int networkDelay(int n, int k, const vector<vector<int>>& links) {
    vector<vector<pair<int, int>>> graph(n + 1);
    for (auto& l : links) graph[l[0]].push_back({l[1], l[2]});
    vector<int> dist(n + 1, -1);
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;
    heap.push({0, k});
    while (!heap.empty()) {
        auto [t, node] = heap.top();
        heap.pop();
        if (dist[node] != -1) continue;
        dist[node] = t;
        for (auto [v, w] : graph[node])
            if (dist[v] == -1) heap.push({t + w, v});
    }
    int best = 0;
    for (int i = 1; i <= n; i++) {
        if (dist[i] == -1) return -1;
        best = max(best, dist[i]);
    }
    return best;
}
''',
    pyd="n, k = _ints(0)\nlinks = [_ints(i) for i in range(1, len(_LINES)) if _words(i)]\nprint(_out(network_delay(n, k, links)))",
    cppd='''auto nk = _ints(0);
vector<vector<int>> links;
for (size_t i = 1; i < _lines().size(); i++) if (!_words(i).empty()) links.push_back(_ints(i));
cout << _out(networkDelay(nk[0], nk[1], links)) << "\\n";''',
    tests=["4 2\n2 1 1\n2 3 1\n3 4 1", "2 1\n1 2 1", "2 2\n1 2 1"],
    hidden=["1 1", "3 1\n1 2 5\n1 3 1\n3 2 1", "3 1\n1 2 1\n2 1 1", "5 1\n1 2 4\n1 3 2\n3 2 1\n2 4 1\n3 4 6\n4 5 3"])

add(id="word-ladder", title="Word Ladder", skill="Graphs", d=3,
    brief="Find the shortest chain of one-letter changes from one word to another.",
    prompt="Turn begin_word into end_word by changing one letter at a time. Every word after the first (including end_word) must be in the word list. Return the number of words in the shortest chain, counting both ends, or 0 if it can't be done.\nInput: line 1 begin_word and end_word, line 2 the word list.",
    ask=["Does the count include both the first and the last word?", "Does end_word have to be in the list?",
         "Should I search with recursion (DFS)?", "Should I return the chain itself?"],
    why="DFS is the wrong tool for shortest paths, and only the length is asked for. Counting both ends, and whether end_word must be in the list, both change the number.",
    cx="O(N)|O(N·L)|*O(N·L²)|O(N²·L)",
    expl="Breadth-first search from begin_word. For each word, try all 26 letters in every position and keep the results that are in the word set. N words × L positions × building a word of length L: O(N·L²).",
    hint="The fewest steps between words is a breadth-first search.",
    steps="words = set of the list; if end_word isn't in it, return 0.\nqueue = [(begin_word, 1)].\nPop a word; for each position and each letter a–z, build the new word.\nIf it's end_word, return steps + 1; if it's in words, remove it and queue it.\nReturn 0.",
    py='''
def ladder_length(begin, end, word_list):
    words = set(word_list)
    if end not in words:
        return 0
    q = deque([(begin, 1)])
    while q:
        word, steps = q.popleft()
        for i in range(len(word)):
            for ch in 'abcdefghijklmnopqrstuvwxyz':
                nxt = word[:i] + ch + word[i + 1:]
                if nxt == end:
                    return steps + 1
                if nxt in words:
                    words.remove(nxt)
                    q.append((nxt, steps + 1))
    return 0
''',
    cpp='''
int ladderLength(const string& begin, const string& end, const vector<string>& wordList) {
    unordered_set<string> words(wordList.begin(), wordList.end());
    if (!words.count(end)) return 0;
    queue<pair<string, int>> q;
    q.push({begin, 1});
    while (!q.empty()) {
        auto [word, steps] = q.front();
        q.pop();
        for (size_t i = 0; i < word.size(); i++) {
            string nxt = word;
            for (char ch = 'a'; ch <= 'z'; ch++) {
                nxt[i] = ch;
                if (nxt == end) return steps + 1;
                if (words.erase(nxt)) q.push({nxt, steps + 1});
            }
        }
    }
    return 0;
}
''',
    pyd="b, e = _words(0)\nprint(_out(ladder_length(b, e, _words(1))))",
    cppd='auto be = _words(0);\nauto list = _words(1);\ncout << _out(ladderLength(be[0], be[1], list)) << "\\n";',
    tests=["hit cog\nhot dot dog lot log cog", "hit cog\nhot dot dog lot log", "a c\na b c"],
    hidden=["hot dog\nhot dog", "red tax\nted tex red tax tad den rex pee", "abc abd\nabd", "lost cost\nmost fist lost cost fish"])

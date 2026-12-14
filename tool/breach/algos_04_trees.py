"""Binary trees and binary search trees."""
from algo_lib import add

TREE_IN = "Input: the tree in level order, with null for a missing child."

add(id="invert-tree", title="Invert Binary Tree", skill="Trees", d=1,
    brief="Mirror a binary tree.",
    prompt="Swap every node's left and right children, all the way down, and return the root. The tree may be empty.\n" + TREE_IN,
    ask=["Should every level be mirrored, or only the top?", "Can the tree be empty?",
         "Should I do it recursively or with a queue?", "Are the values unique?"],
    why="Recursion or a queue is your choice, and the values never matter because you move whole subtrees. Mirroring every level and the empty tree define the job and its edge case.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Visit every node once and swap its two children: O(n) time, plus O(h) stack space for a tree of height h.",
    hint="Swap the root's two children, then do the same to each child.",
    steps="If root is None, return None.\nInvert both children and swap them.\nReturn root.",
    py='''
def invert_tree(root):
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
''',
    cpp='''
TreeNode* invertTree(TreeNode* root) {
    if (!root) return nullptr;
    TreeNode* left = invertTree(root->left);
    root->left = invertTree(root->right);
    root->right = left;
    return root;
}
''',
    pyd="print(_ptree(invert_tree(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _ptree(invertTree(root)) << "\\n";',
    tests=["4 2 7 1 3 6 9", "2 1 3", ""],
    hidden=["1", "1 2", "5 3 8 null 4 7"])

add(id="max-depth", title="Maximum Depth of Binary Tree", skill="Trees", d=1,
    brief="Find how deep a binary tree goes.",
    prompt="Return the number of nodes on the longest path from the root down to a leaf. An empty tree has depth 0.\n" + TREE_IN,
    ask=["Do you count nodes or edges along the path?", "What's the depth of an empty tree?",
         "Should I use recursion?", "Is it a binary search tree?"],
    why="Recursion is your choice, and depth doesn't care how values are ordered. Nodes vs edges and the empty case change the number you return.",
    cx="O(1)|O(log n)|*O(n)|O(n log n)",
    expl="A node's depth is 1 + the deeper of its two children. Every node is visited once: O(n).",
    hint="depth(node) = 1 + max(depth(left), depth(right)).",
    steps="If root is None, return 0.\nReturn 1 + max(depth of left, depth of right).",
    py='''
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
''',
    cpp='''
int maxDepth(TreeNode* root) {
    if (!root) return 0;
    return 1 + max(maxDepth(root->left), maxDepth(root->right));
}
''',
    pyd="print(_out(max_depth(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _out(maxDepth(root)) << "\\n";',
    tests=["3 9 20 null null 15 7", "1 null 2", ""],
    hidden=["1", "1 2 null 3 null 4", "1 2 3 4 5 6 7"])

add(id="same-tree", title="Same Tree", skill="Trees", d=1,
    brief="Check whether two binary trees are identical.",
    prompt="Return true if both trees have exactly the same shape and the same value at every node.\nInput: line 1 the first tree, line 2 the second, each in level order with null for a missing child.",
    ask=["Does the shape have to match, or only the values?", "Can either tree be empty?",
         "Should I compare them level by level?", "Can the values be negative?"],
    why="Level by level is just one approach, and negative values compare like any other. Shape vs values and empty trees decide what 'same' means.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Compare the roots, then the two left subtrees and the two right subtrees. Each pair of nodes is checked once: O(n).",
    hint="Two trees are the same if their roots match and both pairs of subtrees are the same.",
    steps="If both are None: true. If only one is None: false.\nIf the values differ: false.\nReturn same(left, left) and same(right, right).",
    py='''
def is_same_tree(p, q):
    if not p or not q:
        return p is q
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)
''',
    cpp='''
bool isSameTree(TreeNode* p, TreeNode* q) {
    if (!p || !q) return p == q;
    return p->val == q->val && isSameTree(p->left, q->left) && isSameTree(p->right, q->right);
}
''',
    pyd="print(_out(is_same_tree(_btree(0), _btree(1))))",
    cppd='TreeNode* p = _btree(0);\nTreeNode* q = _btree(1);\ncout << _out(isSameTree(p, q)) << "\\n";',
    tests=["1 2 3\n1 2 3", "1 2\n1 null 2", "1 2 1\n1 1 2"],
    hidden=["\n", "1\n", "5 4 null 3\n5 4 null 3", "5 4 null 3\n5 4 null 2"])

add(id="tree-diameter", title="Diameter of Binary Tree", skill="Trees", d=1,
    brief="Find the longest path between any two nodes in a binary tree.",
    prompt="Return the number of edges on the longest path between any two nodes. The path doesn't have to pass through the root.\nInput: the tree in level order (at least one node), with null for a missing child.",
    ask=["Do you count edges or nodes on the path?", "Does the path have to go through the root?",
         "Can I keep the best answer in a variable outside the helper?", "Is the tree balanced?"],
    why="Where you store the best answer is your design, and balance doesn't change the method. Edges vs nodes and whether the root is required both change the answer.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="The longest path through a node is its left height plus its right height. One bottom-up pass computes heights and tracks the best: O(n).",
    hint="For every node, the best path through it uses the height of its left side plus the height of its right side.",
    steps="height(node): None → 0; otherwise 1 + the larger child height.\nInside it, update best = max(best, left height + right height).\nCall height(root), then return best.",
    py='''
def diameter(root):
    best = 0

    def height(node):
        nonlocal best
        if not node:
            return 0
        l = height(node.left)
        r = height(node.right)
        best = max(best, l + r)
        return 1 + max(l, r)

    height(root)
    return best
''',
    cpp='''
int heightAndBest(TreeNode* node, int& best) {
    if (!node) return 0;
    int l = heightAndBest(node->left, best);
    int r = heightAndBest(node->right, best);
    best = max(best, l + r);
    return 1 + max(l, r);
}

int diameter(TreeNode* root) {
    int best = 0;
    heightAndBest(root, best);
    return best;
}
''',
    pyd="print(_out(diameter(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _out(diameter(root)) << "\\n";',
    tests=["1 2 3 4 5", "1 2", "1"],
    hidden=["4 -7 -3 null null -9 -3 9 -7 -4 null 6 null -6 -6 null null 0 6 5 null 9 null null -1 -4 null null null -2",
            "1 2 null 3 null 4", "1 2 3 4 null null 5 6 null null 7"])

add(id="balanced-tree", title="Balanced Binary Tree", skill="Trees", d=1,
    brief="Check whether a binary tree is height-balanced.",
    prompt="Return true if, at every node, the heights of its left and right subtrees differ by at most 1. An empty tree is balanced.\n" + TREE_IN,
    ask=["Does the rule apply at every node, or only at the root?", "How big a height difference is allowed?",
         "Should I compute the heights in a separate pass?", "Do the values need to be sorted?"],
    why="Separate passes or one combined pass is your call, and balance has nothing to do with values. Checking every node and the allowed difference are the definition.",
    cx="O(log n)|*O(n)|O(n log n)|O(n²)",
    expl="Return each subtree's height, or −1 as soon as one is unbalanced, in a single bottom-up pass: O(n). Recomputing heights at every node costs O(n log n) or worse.",
    hint="Make your height function return −1 the moment any subtree is unbalanced.",
    steps="check(node): None → 0.\nl = check(left), r = check(right).\nIf either is −1 or |l − r| > 1, return −1.\nReturn 1 + max(l, r).\nBalanced if check(root) isn't −1.",
    py='''
def is_balanced(root):
    def check(node):
        if not node:
            return 0
        l = check(node.left)
        r = check(node.right)
        if l < 0 or r < 0 or abs(l - r) > 1:
            return -1
        return 1 + max(l, r)

    return check(root) >= 0
''',
    cpp='''
int balancedHeight(TreeNode* node) {
    if (!node) return 0;
    int l = balancedHeight(node->left);
    int r = balancedHeight(node->right);
    if (l < 0 || r < 0 || abs(l - r) > 1) return -1;
    return 1 + max(l, r);
}

bool isBalanced(TreeNode* root) {
    return balancedHeight(root) >= 0;
}
''',
    pyd="print(_out(is_balanced(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _out(isBalanced(root)) << "\\n";',
    tests=["3 9 20 null null 15 7", "1 2 2 3 3 null null 4 4", ""],
    hidden=["1 2 null 3", "1", "1 2 2 3 null null 3 4 null null 4", "1 2 3 4 5 6 null 8"])

add(id="subtree", title="Subtree of Another Tree", skill="Trees", d=1,
    brief="Check whether one binary tree appears inside another.",
    prompt="Return true if root has a node whose whole subtree (that node and everything below it) is identical to subRoot. A tree counts as a subtree of itself.\nInput: line 1 root, line 2 subRoot, each in level order (both non-empty).",
    ask=["Does a match have to include everything below that node?", "Does the whole tree count as a subtree of itself?",
         "Can I turn both trees into strings and compare?", "Will subRoot always be smaller than root?"],
    why="Turning trees into strings is an approach you can pick, and a bigger subRoot simply can't match. Matching everything below the node, and counting the whole tree, decide what a subtree is.",
    cx="O(n)|*O(n·m)|O(n²·m²)|O(2ⁿ)",
    expl="Run a same-tree check from every node of root: up to n starting points × m nodes each = O(n·m). Hashing or serialising can bring it down to O(n + m).",
    hint="Write a same-tree check, then try it from every node in root.",
    steps="same(a, b): both None → true; one None → false; else values equal and both children same.\nis_subtree(root): None → false.\nTrue if same(root, sub), else try root.left and root.right.",
    py='''
def same(a, b):
    if not a or not b:
        return a is b
    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

def is_subtree(root, sub):
    if not root:
        return False
    return same(root, sub) or is_subtree(root.left, sub) or is_subtree(root.right, sub)
''',
    cpp='''
bool sameTree(TreeNode* a, TreeNode* b) {
    if (!a || !b) return a == b;
    return a->val == b->val && sameTree(a->left, b->left) && sameTree(a->right, b->right);
}

bool isSubtree(TreeNode* root, TreeNode* sub) {
    if (!root) return false;
    return sameTree(root, sub) || isSubtree(root->left, sub) || isSubtree(root->right, sub);
}
''',
    pyd="print(_out(is_subtree(_btree(0), _btree(1))))",
    cppd='TreeNode* root = _btree(0);\nTreeNode* sub = _btree(1);\ncout << _out(isSubtree(root, sub)) << "\\n";',
    tests=["3 4 5 1 2\n4 1 2", "3 4 5 1 2 null null null null 0\n4 1 2", "1\n1"],
    hidden=["1 1\n1", "1 2 3\n2 3", "3 4 5 1 null 2\n3 1 2", "4 5 6 1 2\n5"])

add(id="level-order", title="Binary Tree Level Order Traversal", skill="Trees", d=2,
    brief="List a binary tree's values level by level.",
    prompt="Return the values level by level from the top: one list per level, left to right within each level.\nInput: the tree in level order, with null for a missing child. Output: one level per line.",
    ask=["Should each level be its own list?", "Within a level, left to right or right to left?",
         "Can I use a queue?", "Will the tree be complete?"],
    why="A queue is your tool, and the tree's shape doesn't change the method. One list per level and left-to-right order define the output.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Breadth-first search with a queue, taking one level's worth of nodes at a time. Every node enters and leaves the queue once: O(n).",
    hint="Before you start a level, note how many nodes are in the queue.",
    steps="queue = [root] (if there is one).\nWhile the queue isn't empty: size = its length.\nPop size nodes, recording their values and queueing their children.\nAdd that level's values to the result.",
    py='''
def level_order(root):
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res
''',
    cpp='''
vector<vector<int>> levelOrder(TreeNode* root) {
    vector<vector<int>> res;
    if (!root) return res;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        vector<int> level;
        for (int i = (int)q.size(); i > 0; i--) {
            TreeNode* node = q.front();
            q.pop();
            level.push_back(node->val);
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
        res.push_back(level);
    }
    return res;
}
''',
    pyd="print(_out(level_order(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _out(levelOrder(root)) << "\\n";',
    tests=["3 9 20 null null 15 7", "1", ""],
    hidden=["1 2 3 4 null null 5", "1 2 null 3 null 4", "5 4 8 11 null 13 4 7 2 null null 5 1"])

add(id="right-side-view", title="Binary Tree Right Side View", skill="Trees", d=2,
    brief="List what you'd see looking at a binary tree from its right side.",
    prompt="Imagine standing to the right of the tree. Return the values you can see from top to bottom: the rightmost node on each level, even when it's in a left subtree.\n" + TREE_IN,
    ask=["If a level's rightmost node is in the left subtree, can I still see it?", "Should the values go top to bottom?",
         "Can I use breadth-first search?", "Will every node have two children?"],
    why="BFS or DFS is your call, and missing children are normal. Seeing left-subtree nodes and the top-to-bottom order are exactly what this question tests.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Go level by level and keep the last node of each level. Every node is visited once: O(n).",
    hint="Do a level-order traversal and keep only the last value on each level.",
    steps="BFS level by level.\nFor each level, record the value of its last node.\nReturn the recorded values.",
    py='''
def right_side_view(root):
    res = []
    q = deque([root] if root else [])
    while q:
        for i in range(len(q)):
            node = q.popleft()
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(node.val)
    return res
''',
    cpp='''
vector<int> rightSideView(TreeNode* root) {
    vector<int> res;
    queue<TreeNode*> q;
    if (root) q.push(root);
    while (!q.empty()) {
        TreeNode* node = nullptr;
        for (int i = (int)q.size(); i > 0; i--) {
            node = q.front();
            q.pop();
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
        res.push_back(node->val);
    }
    return res;
}
''',
    pyd="print(_out(right_side_view(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _out(rightSideView(root)) << "\\n";',
    tests=["1 2 3 null 5 null 4", "1 null 3", ""],
    hidden=["1 2 3 4", "1 2 3 null 5 null null 6", "7"])

add(id="good-nodes", title="Count Good Nodes in Binary Tree", skill="Trees", d=2,
    brief="Count the nodes that are at least as big as everything above them.",
    prompt="A node is good if no node on the path from the root down to it has a larger value. The root is always good. Return how many good nodes the tree has.\nInput: the tree in level order (at least one node), with null for a missing child.",
    ask=["Is a node that equals the biggest value above it still good?", "Does the root count as good?",
         "Should I use recursion or a stack?", "Can the values be negative?"],
    why="Recursion or a stack is your call, and negatives compare like any number. Ties and the root are the two places where your count could be off by one.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Walk down carrying the biggest value seen on the path so far. A node is good if it's at least that big. Each node is visited once: O(n).",
    hint="Pass the biggest value seen so far down to each child.",
    steps="dfs(node, best): None → 0.\ngood = 1 if node.val >= best else 0.\nbest = max(best, node.val).\nReturn good + dfs(left, best) + dfs(right, best).",
    py='''
def good_nodes(root):
    def dfs(node, best):
        if not node:
            return 0
        good = 1 if node.val >= best else 0
        best = max(best, node.val)
        return good + dfs(node.left, best) + dfs(node.right, best)

    return dfs(root, root.val)
''',
    cpp='''
int countGood(TreeNode* node, int best) {
    if (!node) return 0;
    int good = node->val >= best ? 1 : 0;
    best = max(best, node->val);
    return good + countGood(node->left, best) + countGood(node->right, best);
}

int goodNodes(TreeNode* root) {
    return countGood(root, root->val);
}
''',
    pyd="print(_out(good_nodes(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _out(goodNodes(root)) << "\\n";',
    tests=["3 1 4 3 null 1 5", "3 3 null 4 2", "1"],
    hidden=["-1 -2 -3", "2 null 4 10 8 null null 4", "9 null 3 6"])

add(id="validate-bst", title="Validate Binary Search Tree", skill="Binary search tree", d=2,
    brief="Check whether a binary tree is a valid binary search tree.",
    prompt="Return true if, for every node, every value in its left subtree is strictly smaller and every value in its right subtree is strictly larger. Equal values are not allowed.\nInput: the tree in level order (at least one node), with null for a missing child.",
    ask=["Does the rule cover the whole subtree, or only the direct children?", "Are equal values allowed?",
         "Should I use an in-order traversal?", "Is the tree already balanced?"],
    why="In-order traversal is one approach you can pick, and balance doesn't affect validity. Whole subtrees vs direct children is the classic trap, and equal values decide < vs ≤.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Give each node the range (low, high) it must fall inside: going left tightens high, going right tightens low. Every node is checked once: O(n).",
    hint="Comparing a node with its children isn't enough. Pass down the lowest and highest value each node is allowed to have.",
    steps="valid(node, low, high): None → true.\nIf not low < node.val < high → false.\nReturn valid(left, low, node.val) and valid(right, node.val, high).\nStart with valid(root, −∞, +∞).",
    py='''
def is_valid_bst(root):
    def valid(node, low, high):
        if not node:
            return True
        if not low < node.val < high:
            return False
        return valid(node.left, low, node.val) and valid(node.right, node.val, high)

    return valid(root, float('-inf'), float('inf'))
''',
    cpp='''
bool validRange(TreeNode* node, long long low, long long high) {
    if (!node) return true;
    if (node->val <= low || node->val >= high) return false;
    return validRange(node->left, low, node->val) && validRange(node->right, node->val, high);
}

bool isValidBST(TreeNode* root) {
    return validRange(root, LLONG_MIN, LLONG_MAX);
}
''',
    pyd="print(_out(is_valid_bst(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _out(isValidBST(root)) << "\\n";',
    tests=["2 1 3", "5 1 4 null null 3 6", "1"],
    hidden=["2 2 2", "5 4 6 null null 3 7", "10 5 15 null null 6 20", "3 1 5 0 2 4 6"])

add(id="kth-smallest-bst", title="Kth Smallest Element in a BST", skill="Binary search tree", d=2,
    brief="Find the k-th smallest value in a binary search tree.",
    prompt="Return the k-th smallest value in the binary search tree, counting from 1. k is always between 1 and the number of nodes.\nInput: line 1 the tree in level order, line 2 k.",
    ask=["Is k counted from 1 or from 0?", "Is it a binary search tree, with smaller values on the left?",
         "Can I copy all the values into a list first?", "Should I return the node or its value?"],
    why="Collecting the values first is an approach you may choose, and the brief asks for the value. How k is counted and the BST ordering decide how you walk the tree.",
    cx="O(1)|O(log n)|*O(h + k)|O(n log n)",
    expl="An in-order walk visits a BST's values in sorted order, so stop at the k-th one: O(h + k) for a tree of height h. Sorting every value would be O(n log n).",
    hint="An in-order walk (left, node, right) visits a BST's values smallest first.",
    steps="Use a stack for an in-order walk.\nGo left as far as you can, pushing nodes.\nPop a node: it's the next smallest. If it's the k-th, return its value.\nMove to its right child and repeat.",
    py='''
def kth_smallest(root, k):
    stack = []
    node = root
    while True:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
''',
    cpp='''
int kthSmallest(TreeNode* root, int k) {
    vector<TreeNode*> st;
    TreeNode* node = root;
    while (true) {
        while (node) {
            st.push_back(node);
            node = node->left;
        }
        node = st.back();
        st.pop_back();
        if (--k == 0) return node->val;
        node = node->right;
    }
}
''',
    pyd="print(_out(kth_smallest(_btree(0), _int(1))))",
    cppd='TreeNode* root = _btree(0);\nint k = _int(1);\ncout << _out(kthSmallest(root, k)) << "\\n";',
    tests=["3 1 4 null 2\n1", "5 3 6 2 4 null null 1\n3", "1\n1"],
    hidden=["5 3 6 2 4 null null 1\n6", "2 1 3\n2", "8 4 12 2 6 10 14\n5"])

add(id="lca-bst", title="Lowest Common Ancestor of a BST", skill="Binary search tree", d=2,
    brief="Find the lowest common ancestor of two nodes in a binary search tree.",
    prompt="p and q are the values of two different nodes in the binary search tree. Return the value of their lowest common ancestor: the deepest node that has both of them in its subtree (a node counts as its own descendant).\nInput: line 1 the tree in level order, line 2 p and q.",
    ask=["Can a node count as its own ancestor?", "Is it a binary search tree?",
         "Should I record every node's parent?", "Will p always be smaller than q?"],
    why="Parent pointers are an approach, and p and q can come in either order without changing the method. Whether a node is its own ancestor, and the BST ordering, decide the answer and the shortcut.",
    cx="O(1)|*O(h)|O(n)|O(n log n)",
    expl="Start at the root: if both values are smaller go left, if both are larger go right, otherwise this node splits them and is the answer. One path down: O(h).",
    hint="Use the BST ordering. Where do p and q go their separate ways?",
    steps="node = root.\nIf p and q are both smaller than node, go left; if both larger, go right.\nOtherwise return node's value.",
    py='''
def lowest_common_ancestor(root, p, q):
    node = root
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val
    return None
''',
    cpp='''
int lowestCommonAncestor(TreeNode* root, int p, int q) {
    TreeNode* node = root;
    while (node) {
        if (p < node->val && q < node->val) node = node->left;
        else if (p > node->val && q > node->val) node = node->right;
        else return node->val;
    }
    return -1;
}
''',
    pyd="p, q = _ints(1)\nprint(_out(lowest_common_ancestor(_btree(0), p, q)))",
    cppd='TreeNode* root = _btree(0);\nauto pq = _ints(1);\ncout << _out(lowestCommonAncestor(root, pq[0], pq[1])) << "\\n";',
    tests=["6 2 8 0 4 7 9 null null 3 5\n2 8", "6 2 8 0 4 7 9 null null 3 5\n2 4", "2 1\n2 1"],
    hidden=["6 2 8 0 4 7 9 null null 3 5\n3 5", "6 2 8 0 4 7 9 null null 3 5\n0 5",
            "6 2 8 0 4 7 9 null null 3 5\n9 7", "5 3 6 2 4 null null 1\n1 4"])

add(id="build-tree", title="Construct Binary Tree from Preorder and Inorder", skill="Trees", d=2,
    brief="Rebuild a binary tree from two of its traversals.",
    prompt="preorder and inorder are traversals of the same binary tree, and every value is unique. Build the tree and return its root.\nInput: line 1 preorder, line 2 inorder. Output: the tree in level order.",
    ask=["Are all the values unique?", "Do both lists describe the same tree?",
         "Can I use a dictionary to find positions quickly?", "Should I return the tree's height too?"],
    why="A position dictionary is a tool you choose, and only the tree is asked for. Unique values are what let you split inorder at the root, and both lists must match for an answer to exist.",
    cx="O(log n)|*O(n)|O(n log n)|O(n²)",
    expl="preorder's first value is the root, and its position in inorder splits the left and right subtrees. With a value → index dictionary each node costs O(1): O(n) total.",
    hint="The first preorder value is the root. Where does it sit in inorder?",
    steps="Map each inorder value to its index.\nbuild(lo, hi): if lo > hi, return None.\nroot = the next preorder value; mid = its inorder index.\nroot.left = build(lo, mid − 1); root.right = build(mid + 1, hi).\nReturn build(0, n − 1).",
    py='''
def build_tree(preorder, inorder):
    index = {v: i for i, v in enumerate(inorder)}
    it = iter(preorder)

    def build(lo, hi):
        if lo > hi:
            return None
        root = TreeNode(next(it))
        mid = index[root.val]
        root.left = build(lo, mid - 1)
        root.right = build(mid + 1, hi)
        return root

    return build(0, len(inorder) - 1)
''',
    cpp='''
TreeNode* buildRange(const vector<int>& pre, int& next, unordered_map<int, int>& index, int lo, int hi) {
    if (lo > hi) return nullptr;
    TreeNode* root = new TreeNode(pre[next++]);
    int mid = index[root->val];
    root->left = buildRange(pre, next, index, lo, mid - 1);
    root->right = buildRange(pre, next, index, mid + 1, hi);
    return root;
}

TreeNode* buildTree(const vector<int>& preorder, const vector<int>& inorder) {
    unordered_map<int, int> index;
    for (int i = 0; i < (int)inorder.size(); i++) index[inorder[i]] = i;
    int next = 0;
    return buildRange(preorder, next, index, 0, (int)inorder.size() - 1);
}
''',
    pyd="print(_ptree(build_tree(_ints(0), _ints(1))))",
    cppd='auto pre = _ints(0), in = _ints(1);\ncout << _ptree(buildTree(pre, in)) << "\\n";',
    tests=["3 9 20 15 7\n9 3 15 20 7", "-1\n-1", "1 2\n2 1"],
    hidden=["1 2 3\n1 2 3", "1 2 4 5 3 6 7\n4 2 5 1 6 3 7", "\n", "4 2 1 3 6\n1 2 3 4 6"])

add(id="max-path-sum", title="Binary Tree Maximum Path Sum", skill="Trees", d=3,
    brief="Find the path through a binary tree with the biggest total.",
    prompt="A path runs between any two nodes along parent–child links, uses each node at most once and has at least one node; it doesn't have to pass through the root. Values can be negative. Return the largest sum of values on any path.\nInput: the tree in level order (at least one node), with null for a missing child.",
    ask=["Does the path have to pass through the root?", "Can values be negative, and must a path have at least one node?",
         "Can I keep the best sum in a variable outside the helper?", "Will the tree be balanced?"],
    why="Where you keep the best sum is your design, and balance doesn't matter. Root-or-not and negative values (with at least one node) are exactly the cases that break simple answers.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="For each node, work out the best downward path starting there (dropping negative branches), and update the answer with node + best left + best right. One bottom-up pass: O(n).",
    hint="At each node, a branch that adds up to less than 0 is better left out.",
    steps="gain(node): None → 0.\nl = max(gain(left), 0); r = max(gain(right), 0).\nbest = max(best, node.val + l + r).\nReturn node.val + max(l, r).\nStart best at −∞, call gain(root), return best.",
    py='''
def max_path_sum(root):
    best = float('-inf')

    def gain(node):
        nonlocal best
        if not node:
            return 0
        l = max(gain(node.left), 0)
        r = max(gain(node.right), 0)
        best = max(best, node.val + l + r)
        return node.val + max(l, r)

    gain(root)
    return best
''',
    cpp='''
int pathGain(TreeNode* node, int& best) {
    if (!node) return 0;
    int l = max(pathGain(node->left, best), 0);
    int r = max(pathGain(node->right, best), 0);
    best = max(best, node->val + l + r);
    return node->val + max(l, r);
}

int maxPathSum(TreeNode* root) {
    int best = INT_MIN;
    pathGain(root, best);
    return best;
}
''',
    pyd="print(_out(max_path_sum(_btree(0))))",
    cppd='TreeNode* root = _btree(0);\ncout << _out(maxPathSum(root)) << "\\n";',
    tests=["1 2 3", "-10 9 20 null null 15 7", "-3"],
    hidden=["2 -1", "-2 -1", "5 4 8 11 null 13 4 7 2 null null null 1", "1 -2 -3 1 3 -2 null -1"])

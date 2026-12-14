"""Linked lists."""
from algo_lib import add

add(id="reverse-list", title="Reverse Linked List", skill="Linked list", d=1,
    brief="Reverse a linked list.",
    prompt="Reverse the singly linked list and return the new head. The list may be empty.\nInput: the list's values in order.",
    ask=["Can the list be empty?", "Is it singly or doubly linked?",
         "Should I use recursion or a loop?", "Will all the values be different?"],
    why="Loop or recursion is your choice, and repeated values don't matter when you move pointers. Empty input and the kind of list decide your edge cases and which pointers you flip.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Walk the list once, pointing each node's next back at the node before it. O(n) time, O(1) space.",
    hint="Keep three pointers: prev, cur and the next node you're about to lose.",
    steps="prev = None, cur = head.\nWhile cur: nxt = cur.next; cur.next = prev; prev = cur; cur = nxt.\nReturn prev.",
    py='''
def reverse_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
''',
    cpp='''
ListNode* reverseList(ListNode* head) {
    ListNode* prev = nullptr;
    ListNode* cur = head;
    while (cur) {
        ListNode* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
    }
    return prev;
}
''',
    pyd="print(_plist(reverse_list(_blist(_ints(0)))))",
    cppd='ListNode* head = _blist(_ints(0));\ncout << _plist(reverseList(head)) << "\\n";',
    tests=["1 2 3 4 5", "1 2", ""],
    hidden=["7", "3 3 1", "-1 0 9 8"])

add(id="merge-two-lists", title="Merge Two Sorted Lists", skill="Linked list", d=1,
    brief="Merge two sorted linked lists into one.",
    prompt="list1 and list2 are each sorted ascending, and either may be empty. Merge them into one sorted list by relinking their nodes, and return its head.\nInput: line 1 list1, line 2 list2.",
    ask=["Are both lists already sorted?", "Can either list be empty?",
         "Should I use a dummy head node?", "Should I solve it recursively?"],
    why="A dummy head or recursion is your design. Sorted inputs are what make one merge pass work, and empty lists are the edge case.",
    cx="O(1)|O(log n)|*O(n + m)|O(n·m)",
    expl="Keep taking the smaller front node and attaching it to the result. Each node moves once: O(n + m) time, O(1) extra space.",
    hint="Start from a dummy node so you never have to special-case the head.",
    steps="dummy = new node; tail = dummy.\nWhile both lists have nodes: attach the smaller front node to tail and advance that list.\nAttach whatever is left.\nReturn dummy.next.",
    py='''
def merge_two_lists(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next
''',
    cpp='''
ListNode* mergeTwoLists(ListNode* a, ListNode* b) {
    ListNode dummy;
    ListNode* tail = &dummy;
    while (a && b) {
        if (a->val <= b->val) {
            tail->next = a;
            a = a->next;
        } else {
            tail->next = b;
            b = b->next;
        }
        tail = tail->next;
    }
    tail->next = a ? a : b;
    return dummy.next;
}
''',
    pyd="print(_plist(merge_two_lists(_blist(_ints(0)), _blist(_ints(1)))))",
    cppd='ListNode* a = _blist(_ints(0));\nListNode* b = _blist(_ints(1));\ncout << _plist(mergeTwoLists(a, b)) << "\\n";',
    tests=["1 2 4\n1 3 4", "\n", "\n0"],
    hidden=["5\n1 2 3", "1 1 1\n1", "-3 0 7\n-2 8 9"])

add(id="list-cycle", title="Linked List Cycle", skill="Linked list", d=1,
    brief="Check whether a linked list loops back on itself.",
    prompt="Return true if following next pointers from head ever reaches a node twice. Use O(1) extra memory.\nInput: line 1 the values, line 2 pos: the index the last node links back to, or -1 for no loop. The driver builds the loop; your function only gets head.",
    ask=["Can I use extra memory to remember the nodes I've seen?", "Can the list be empty?",
         "Will all the values be unique?", "Should I return where the loop starts?"],
    why="You compare nodes, not values, so repeats don't matter, and the brief only asks whether there's a loop. The memory limit is what rules out a set, and an empty list is the edge case.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Floyd's tortoise and hare: slow moves 1 step, fast moves 2. With a loop, fast eventually lands on slow; without one, fast reaches the end. O(n) time, O(1) space.",
    hint="Use two pointers that move at different speeds.",
    steps="slow = fast = head.\nWhile fast and fast.next: slow = slow.next; fast = fast.next.next.\nIf slow is fast, return true.\nReturn false.",
    py='''
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
''',
    cpp='''
bool hasCycle(ListNode* head) {
    ListNode* slow = head;
    ListNode* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}
''',
    pyd='''
head = _blist(_ints(0))
pos = _int(1)
if pos >= 0:
    nodes = []
    n = head
    while n:
        nodes.append(n)
        n = n.next
    nodes[-1].next = nodes[pos]
print(_out(has_cycle(head)))
''',
    cppd='''ListNode* head = _blist(_ints(0));
int pos = _int(1);
if (pos >= 0) {
    vector<ListNode*> nodes;
    for (ListNode* n = head; n; n = n->next) nodes.push_back(n);
    nodes.back()->next = nodes[pos];
}
cout << _out(hasCycle(head)) << "\\n";''',
    tests=["3 2 0 -4\n1", "1 2\n0", "1\n-1"],
    hidden=["\n-1", "1\n0", "1 2 3 4 5\n-1", "1 2 3 4 5\n4"])

add(id="reorder-list", title="Reorder List", skill="Linked list", d=2,
    brief="Shuffle a linked list by taking nodes alternately from the front and the back.",
    prompt="Rearrange L0 → L1 → … → Ln into L0 → Ln → L1 → Ln−1 → L2 → … by relinking the nodes (don't just swap values). Change the list in place; the function returns nothing.\nInput: the list's values (possibly empty).",
    ask=["Do I have to relink the nodes, or can I swap values?", "Should I change the list in place, or return a new one?",
         "Can I store the nodes in an array?", "Will the list always have an even number of nodes?"],
    why="An array is an approach you can choose, and the method works for odd and even lengths. Relinking vs swapping and in-place vs new decide what you're allowed to do.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Find the middle with slow/fast pointers, reverse the second half, then weave the two halves together. Each step is one pass: O(n) time, O(1) space.",
    hint="It's three things you already know: find the middle, reverse a list, merge two lists.",
    steps="Find the middle with slow and fast pointers.\nCut after the middle and reverse the second half.\nAlternate nodes from the first half and the reversed second half.",
    py='''
def reorder_list(head):
    if not head:
        return
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    slow.next = None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next
        first.next = second
        second.next = n1
        first, second = n1, n2
''',
    cpp='''
void reorderList(ListNode* head) {
    if (!head) return;
    ListNode* slow = head;
    ListNode* fast = head;
    while (fast->next && fast->next->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    ListNode* second = slow->next;
    slow->next = nullptr;
    ListNode* prev = nullptr;
    while (second) {
        ListNode* nxt = second->next;
        second->next = prev;
        prev = second;
        second = nxt;
    }
    ListNode* first = head;
    second = prev;
    while (second) {
        ListNode* n1 = first->next;
        ListNode* n2 = second->next;
        first->next = second;
        second->next = n1;
        first = n1;
        second = n2;
    }
}
''',
    pyd="head = _blist(_ints(0))\nreorder_list(head)\nprint(_plist(head))",
    cppd='ListNode* head = _blist(_ints(0));\nreorderList(head);\ncout << _plist(head) << "\\n";',
    tests=["1 2 3 4", "1 2 3 4 5", ""],
    hidden=["1", "1 2", "10 20 30 40 50 60 70"])

add(id="remove-nth", title="Remove Nth Node From End of List", skill="Linked list", d=2,
    brief="Remove a node, counting from the end of a linked list.",
    prompt="Remove the n-th node from the end (n = 1 is the last node) and return the head. n is always between 1 and the list's length. Try to do it in one pass.\nInput: line 1 the list's values, line 2 n.",
    ask=["Is n counted from 1, with 1 meaning the last node?", "Can n be bigger than the list?",
         "Can I count the length first?", "Should I free the removed node's memory?"],
    why="Counting the length first is your call (one pass is a bonus), and freeing memory doesn't change the answer. How n is counted and whether it can be out of range set the edge cases.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Move a lead pointer n steps ahead, then move both pointers until the lead reaches the end. The trailing pointer stops just before the node to remove. One pass: O(n).",
    hint="Start a second pointer n steps ahead. A dummy node in front makes removing the head easy.",
    steps="dummy → head. fast = slow = dummy.\nMove fast n steps.\nMove both until fast.next is None.\nslow.next = slow.next.next. Return dummy.next.",
    py='''
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next
''',
    cpp='''
ListNode* removeNthFromEnd(ListNode* head, int n) {
    ListNode dummy(0, head);
    ListNode* fast = &dummy;
    ListNode* slow = &dummy;
    for (int i = 0; i < n; i++) fast = fast->next;
    while (fast->next) {
        fast = fast->next;
        slow = slow->next;
    }
    slow->next = slow->next->next;
    return dummy.next;
}
''',
    pyd="print(_plist(remove_nth_from_end(_blist(_ints(0)), _int(1))))",
    cppd='ListNode* head = _blist(_ints(0));\nint n = _int(1);\ncout << _plist(removeNthFromEnd(head, n)) << "\\n";',
    tests=["1 2 3 4 5\n2", "1\n1", "1 2\n1"],
    hidden=["1 2\n2", "1 2 3\n3", "5 6 7 8\n1"])

add(id="add-two-numbers", title="Add Two Numbers", skill="Linked list", d=2,
    brief="Add two numbers that are stored as linked lists of digits.",
    prompt="Each list holds a non-negative number with its digits reversed (ones digit first), one digit per node, with no leading zeros except the number 0. Return their sum as a list in the same reversed form. The numbers can be any length.\nInput: line 1 the first number's digits, line 2 the second's (each ones digit first).",
    ask=["Are the digits stored ones-digit first, or biggest first?", "Can the two numbers have different lengths?",
         "Should I make new nodes for the answer?", "Can a digit be negative?"],
    why="Making new nodes is your choice, and digits are always 0–9. Digit order decides which direction you add in, and different lengths are the edge case.",
    cx="O(1)|O(log n)|*O(max(m, n))|O(m·n)",
    expl="Add digit by digit like on paper, carrying into the next node. One pass over the longer list: O(max(m, n)).",
    hint="Because the ones digits come first, you can add from the front, carrying as you go.",
    steps="dummy; carry = 0.\nWhile either list has nodes, or carry isn't 0: total = carry + both digits (0 if a list ran out).\nAppend total % 10; carry = total // 10; move both lists on.\nReturn dummy.next.",
    py='''
def add_two_numbers(a, b):
    dummy = tail = ListNode()
    carry = 0
    while a or b or carry:
        total = carry + (a.val if a else 0) + (b.val if b else 0)
        tail.next = ListNode(total % 10)
        tail = tail.next
        carry = total // 10
        a = a.next if a else None
        b = b.next if b else None
    return dummy.next
''',
    cpp='''
ListNode* addTwoNumbers(ListNode* a, ListNode* b) {
    ListNode dummy;
    ListNode* tail = &dummy;
    int carry = 0;
    while (a || b || carry) {
        int total = carry + (a ? a->val : 0) + (b ? b->val : 0);
        tail->next = new ListNode(total % 10);
        tail = tail->next;
        carry = total / 10;
        a = a ? a->next : nullptr;
        b = b ? b->next : nullptr;
    }
    return dummy.next;
}
''',
    pyd="print(_plist(add_two_numbers(_blist(_ints(0)), _blist(_ints(1)))))",
    cppd='ListNode* a = _blist(_ints(0));\nListNode* b = _blist(_ints(1));\ncout << _plist(addTwoNumbers(a, b)) << "\\n";',
    tests=["2 4 3\n5 6 4", "0\n0", "9 9 9 9 9 9 9\n9 9 9 9"],
    hidden=["1\n9 9", "5\n5", "1 8\n0", "3 2 1\n7 8"])

add(id="copy-random-list", title="Copy List with Random Pointer", skill="Linked list", d=2,
    brief="Make a deep copy of a linked list whose nodes also point at random nodes.",
    prompt="Each Node has val, next and random, where random points at any node in the list or at None. Return a deep copy: brand-new nodes with the same values, whose next and random point at the new nodes, never at the old ones.\nInput: one node per line as \"value random-index\" (the index random points at, or null).",
    ask=["Must the copy's random pointers point into the new list, not the old one?", "Can random be null?",
         "Can I use a dictionary from old nodes to new ones?", "Should the copy be sorted by value?"],
    why="A dictionary is a tool you're free to use, and the copy keeps the original order. Where the new random pointers must point, and whether they can be null, are what make the copy tricky.",
    cx="O(1)|O(log n)|*O(n)|O(n²)",
    expl="Pass 1 makes a copy of every node in a dictionary old → new. Pass 2 sets each copy's next and random through that dictionary. O(n) time and space; an interleaving trick gets O(1) extra space.",
    hint="Map each old node to its copy first; then wiring up next and random is just a lookup.",
    steps="If head is None, return None.\nFirst pass: copies[old] = Node(old.val) for every node.\nSecond pass: copies[old].next = copies.get(old.next); copies[old].random = copies.get(old.random).\nReturn copies[head].",
    py_extra='''
class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random
''',
    cpp_extra='''
struct Node {
    int val;
    Node* next;
    Node* random;
    Node(int x) : val(x), next(nullptr), random(nullptr) {}
};
''',
    note_py="# A Node has .val, .next and .random", note_cpp="// struct Node { int val; Node* next; Node* random; };",
    py='''
def copy_random_list(head):
    if not head:
        return None
    copies = {}
    node = head
    while node:
        copies[node] = Node(node.val)
        node = node.next
    node = head
    while node:
        copies[node].next = copies.get(node.next)
        copies[node].random = copies.get(node.random)
        node = node.next
    return copies[head]
''',
    cpp='''
Node* copyRandomList(Node* head) {
    if (!head) return nullptr;
    unordered_map<Node*, Node*> copies;
    for (Node* n = head; n; n = n->next) copies[n] = new Node(n->val);
    for (Node* n = head; n; n = n->next) {
        copies[n]->next = n->next ? copies[n->next] : nullptr;
        copies[n]->random = n->random ? copies[n->random] : nullptr;
    }
    return copies[head];
}
''',
    pyd='''
rows = [_words(i) for i in range(len(_LINES)) if _words(i)]
nodes = [Node(int(r[0])) for r in rows]
for i, r in enumerate(rows):
    if i + 1 < len(nodes):
        nodes[i].next = nodes[i + 1]
    if r[1] != 'null':
        nodes[i].random = nodes[int(r[1])]
old = set(map(id, nodes))
copy = copy_random_list(nodes[0] if nodes else None)
cl = []
n = copy
while n and len(cl) <= 1000:
    cl.append(n)
    n = n.next
pos = {id(x): i for i, x in enumerate(cl)}
if any(id(x) in old or (x.random is not None and id(x.random) in old) for x in cl):
    print('the copy points at original nodes')
elif not cl:
    print('empty')
else:
    print('\\n'.join(f"{x.val} {'null' if x.random is None else pos.get(id(x.random), 'outside')}" for x in cl))
''',
    cppd='''vector<vector<string>> rows;
for (size_t i = 0; i < _lines().size(); i++) if (!_words(i).empty()) rows.push_back(_words(i));
vector<Node*> nodes;
for (auto& r : rows) nodes.push_back(new Node(stoi(r[0])));
for (size_t i = 0; i < rows.size(); i++) {
    if (i + 1 < nodes.size()) nodes[i]->next = nodes[i + 1];
    if (rows[i][1] != "null") nodes[i]->random = nodes[stoi(rows[i][1])];
}
unordered_set<Node*> old(nodes.begin(), nodes.end());
Node* copy = copyRandomList(nodes.empty() ? nullptr : nodes[0]);
vector<Node*> cl;
for (Node* n = copy; n && cl.size() <= 1000; n = n->next) cl.push_back(n);
unordered_map<Node*, int> pos;
for (size_t i = 0; i < cl.size(); i++) pos[cl[i]] = (int)i;
bool reused = false;
for (Node* x : cl) if (old.count(x) || (x->random && old.count(x->random))) reused = true;
if (reused) cout << "the copy points at original nodes\\n";
else if (cl.empty()) cout << "empty\\n";
else for (Node* x : cl) cout << x->val << " " << (!x->random ? string("null") : pos.count(x->random) ? to_string(pos[x->random]) : string("outside")) << "\\n";''',
    tests=["7 null\n13 0\n11 4\n10 2\n1 0", "1 1\n2 1", "3 null\n3 0\n3 null"],
    hidden=["", "5 0", "1 2\n2 0\n3 1\n4 3"])

add(id="merge-k-lists", title="Merge k Sorted Lists", skill="Heap", d=3,
    brief="Merge several sorted linked lists into one.",
    prompt="You get k linked lists, each sorted ascending; some may be empty. Merge them into one sorted list and return its head. k can be large, so merging one list at a time is too slow.\nInput: one list per line; a line with just '-' is an empty list.",
    ask=["Can some of the lists be empty?", "How many lists could there be?",
         "Can I use a heap?", "Can I reuse the existing nodes?"],
    why="A heap is a tool you choose, and reusing nodes is fine either way. Empty lists are the edge case, and the number of lists decides whether merging one at a time is fast enough.",
    cx="O(N)|*O(N log k)|O(N·k)|O(N²)",
    expl="Keep the front node of every list in a min-heap. Pop the smallest, attach it and push its next. Each of the N nodes passes through a heap of size k: O(N log k).",
    hint="A min-heap always knows which list's front node is smallest.",
    steps="Push the head of every non-empty list onto a min-heap (by value).\nWhile the heap isn't empty: pop the smallest, attach it, and push its next node if there is one.\nReturn dummy.next.",
    py='''
def merge_k_lists(lists):
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        val, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
''',
    cpp='''
ListNode* mergeKLists(vector<ListNode*>& lists) {
    auto cmp = [](ListNode* a, ListNode* b) { return a->val > b->val; };
    priority_queue<ListNode*, vector<ListNode*>, decltype(cmp)> pq(cmp);
    for (ListNode* n : lists)
        if (n) pq.push(n);
    ListNode dummy;
    ListNode* tail = &dummy;
    while (!pq.empty()) {
        ListNode* n = pq.top();
        pq.pop();
        tail->next = n;
        tail = n;
        if (n->next) pq.push(n->next);
    }
    return dummy.next;
}
''',
    pyd="lists = [None if _words(i)[0] == '-' else _blist(_ints(i)) for i in range(len(_LINES)) if _words(i)]\nprint(_plist(merge_k_lists(lists)))",
    cppd='''vector<ListNode*> lists;
for (size_t i = 0; i < _lines().size(); i++) {
    auto w = _words(i);
    if (w.empty()) continue;
    lists.push_back(w[0] == "-" ? nullptr : _blist(_ints(i)));
}
cout << _plist(mergeKLists(lists)) << "\\n";''',
    tests=["1 4 5\n1 3 4\n2 6", "", "-"],
    hidden=["-\n1", "5\n4\n3\n2\n1", "-2 -1 0\n-\n-3 10", "1 1 1\n1 1"])

add(id="reverse-k-group", title="Reverse Nodes in k-Group", skill="Linked list", d=3,
    brief="Reverse a linked list in chunks.",
    prompt="Reverse the list's nodes k at a time and return the new head. If fewer than k nodes are left at the end, leave them as they are. Relink the nodes rather than swapping values, using O(1) extra memory.\nInput: line 1 the list's values, line 2 k (k ≥ 1).",
    ask=["What happens to the last few nodes if fewer than k are left?", "Can I swap the values instead of relinking nodes?",
         "Should I solve it recursively?", "Will k always be smaller than 10?"],
    why="Recursion is your design choice, and the size of k doesn't change the method. The leftover rule and relinking-only are the two rules that shape the answer.",
    cx="O(1)|O(log n)|*O(n)|O(n·k)",
    expl="Walk the list group by group: check k nodes exist, reverse them in place, and connect the previous group's tail to the new group head. Each node is touched a constant number of times: O(n) time, O(1) space.",
    hint="Before reversing a group, check that k nodes are really there.",
    steps="dummy → head; group_prev = dummy.\nLoop: find the k-th node after group_prev; if it's missing, stop.\nReverse the k nodes after group_prev.\nConnect group_prev to the new front, then move group_prev to the group's new tail.",
    py='''
def reverse_k_group(head, k):
    dummy = ListNode(0, head)
    group_prev = dummy
    while True:
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next
        group_next = kth.next
        prev, cur = group_next, group_prev.next
        while cur is not group_next:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        first = group_prev.next
        group_prev.next = kth
        group_prev = first
''',
    cpp='''
ListNode* reverseKGroup(ListNode* head, int k) {
    ListNode dummy(0, head);
    ListNode* groupPrev = &dummy;
    while (true) {
        ListNode* kth = groupPrev;
        for (int i = 0; i < k; i++) {
            kth = kth->next;
            if (!kth) return dummy.next;
        }
        ListNode* groupNext = kth->next;
        ListNode* prev = groupNext;
        ListNode* cur = groupPrev->next;
        while (cur != groupNext) {
            ListNode* nxt = cur->next;
            cur->next = prev;
            prev = cur;
            cur = nxt;
        }
        ListNode* first = groupPrev->next;
        groupPrev->next = kth;
        groupPrev = first;
    }
}
''',
    pyd="print(_plist(reverse_k_group(_blist(_ints(0)), _int(1))))",
    cppd='ListNode* head = _blist(_ints(0));\nint k = _int(1);\ncout << _plist(reverseKGroup(head, k)) << "\\n";',
    tests=["1 2 3 4 5\n2", "1 2 3 4 5\n3", "1\n1"],
    hidden=["1 2 3 4\n4", "1 2 3 4 5 6 7 8\n3", "1 2\n3", "4 5 6\n1"])

add(id="lru-cache", title="LRU Cache", skill="Design", d=2,
    brief="Build a cache that throws out the least recently used item when it's full.",
    prompt="Implement LRUCache(capacity) with get(key), which returns the value or -1, and put(key, value), which adds or updates a key. When adding a new key would go over capacity, first remove the key used least recently. Both get and put count as using a key, and both must be O(1).\nInput: line 1 the capacity, then operations like \"put 1 10\" or \"get 1\". The driver prints each get's result.",
    ask=["Does get count as using a key, or only put?", "What should get return for a missing key?",
         "Can I use a built-in ordered dictionary?", "Will the keys always be integers?"],
    why="What you build it from is your call (interviewers often want the map + linked list), and the keys are always integers. Whether get refreshes a key changes what gets evicted, and the missing-key value is what get returns.",
    cx="*O(1)|O(log n)|O(n)|O(n log n)",
    expl="A hash map finds a key's node, and a doubly linked list keeps keys in order of use. Moving a node to the front or dropping the back is O(1), so get and put are O(1).",
    hint="Combine a dictionary (key → node) with a doubly linked list ordered by most recent use.",
    steps="get: if the key is missing return -1; otherwise move its node to the front and return its value.\nput: if the key exists, update it and move it to the front.\nOtherwise add a new node at the front; if that goes over capacity, remove the back node and delete its key.",
    py='''
class DNode:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}
        self.head = DNode()
        self.tail = DNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_front(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node)
        self._add_front(node)
        return node.val

    def put(self, key, value):
        if key in self.map:
            node = self.map[key]
            node.val = value
            self._remove(node)
            self._add_front(node)
            return
        if len(self.map) == self.cap:
            lru = self.tail.prev
            self._remove(lru)
            del self.map[lru.key]
        node = DNode(key, value)
        self.map[key] = node
        self._add_front(node)
''',
    py_starter_code='''class LRUCache:
    def __init__(self, capacity):
        # your code here
        pass

    def get(self, key):
        # your code here
        pass

    def put(self, key, value):
        # your code here
        pass
''',
    cpp='''
class LRUCache {
public:
    LRUCache(int capacity) : cap(capacity) {}

    int get(int key) {
        auto it = pos.find(key);
        if (it == pos.end()) return -1;
        order.splice(order.begin(), order, it->second);
        return it->second->second;
    }

    void put(int key, int value) {
        auto it = pos.find(key);
        if (it != pos.end()) {
            it->second->second = value;
            order.splice(order.begin(), order, it->second);
            return;
        }
        if ((int)order.size() == cap) {
            pos.erase(order.back().first);
            order.pop_back();
        }
        order.emplace_front(key, value);
        pos[key] = order.begin();
    }

private:
    int cap;
    list<pair<int, int>> order;
    unordered_map<int, list<pair<int, int>>::iterator> pos;
};
''',
    cpp_starter_code='''class LRUCache {
public:
    LRUCache(int capacity) {
        // your code here
    }

    int get(int key) {
        // your code here
        return 0;
    }

    void put(int key, int value) {
        // your code here
    }
};
''',
    pyd='''
c = LRUCache(_int(0))
out = []
for i in range(1, len(_LINES)):
    w = _words(i)
    if not w:
        continue
    if w[0] == 'put':
        c.put(int(w[1]), int(w[2]))
    else:
        out.append(str(c.get(int(w[1]))))
print('\\n'.join(out))
''',
    cppd='''LRUCache c(_int(0));
for (size_t i = 1; i < _lines().size(); i++) {
    auto w = _words(i);
    if (w.empty()) continue;
    if (w[0] == "put") c.put(stoi(w[1]), stoi(w[2]));
    else cout << c.get(stoi(w[1])) << "\\n";
}''',
    tests=["2\nput 1 1\nput 2 2\nget 1\nput 3 3\nget 2\nput 4 4\nget 1\nget 3\nget 4",
           "1\nput 2 1\nget 2\nput 3 2\nget 2\nget 3", "2\nget 5"],
    hidden=["2\nput 1 1\nput 2 2\nput 1 10\nput 3 3\nget 1\nget 2\nget 3",
            "3\nput 1 1\nput 2 2\nput 3 3\nget 1\nput 4 4\nget 2\nget 3\nget 1\nget 4",
            "2\nput 2 1\nput 1 1\nput 2 3\nput 4 1\nget 1\nget 2"])

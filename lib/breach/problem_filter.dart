import 'room.dart';

/// The three groups of problem kinds on the setup screen.
enum ProblemGroup {
  coding('Coding'),
  interview('Interview'),
  quick('Quick fire');

  const ProblemGroup(this.label);
  final String label;
}

/// One choice on the setup screen: a family of code problems (by skill) or
/// one non-code room type. [related] lists the kinds used to fill a run
/// when too few rooms match, closest first.
class ProblemKind {
  const ProblemKind(this.id, this.label, this.group, {this.type, this.skills = const {}, this.related = const []});
  final String id;
  final String label;
  final ProblemGroup group;
  final RoomType? type;
  final Set<String> skills;
  final List<String> related;

  bool matches(Room r) => type != null ? r.type == type : r.type == RoomType.code && skills.contains(r.skill);
}

const problemKinds = <ProblemKind>[
  // Coding: the families of tool/breach/algos_*.py.
  ProblemKind('arrays', 'Arrays & hashing', ProblemGroup.coding,
      skills: {'Arrays', 'Hashing', 'Two pointers', 'Sliding window', 'Intervals', 'Matrices'},
      related: ['stack-search', 'dp', 'big_o']),
  ProblemKind('stack-search', 'Stacks & binary search', ProblemGroup.coding,
      skills: {'Stack', 'Stacks', 'Binary search'}, related: ['arrays', 'linked']),
  ProblemKind('linked', 'Linked lists & design', ProblemGroup.coding,
      skills: {'Linked list', 'Design'}, related: ['stack-search', 'trees']),
  ProblemKind('trees', 'Trees & tries', ProblemGroup.coding,
      skills: {'Trees', 'Binary search tree', 'Tries'}, related: ['graphs', 'linked', 'backtracking']),
  ProblemKind('heaps', 'Heaps & greedy', ProblemGroup.coding,
      skills: {'Heap', 'Greedy'}, related: ['arrays', 'graphs', 'dp']),
  ProblemKind('graphs', 'Graphs', ProblemGroup.coding,
      skills: {'Graphs', 'Union-find'}, related: ['trees', 'backtracking']),
  ProblemKind('backtracking', 'Backtracking', ProblemGroup.coding,
      skills: {'Backtracking'}, related: ['dp', 'trees']),
  ProblemKind('dp', 'Dynamic programming', ProblemGroup.coding,
      skills: {'Dynamic programming'}, related: ['backtracking', 'arrays']),
  ProblemKind('math', 'Math & bits', ProblemGroup.coding,
      skills: {'Math', 'Bit manipulation'}, related: ['arrays', 'big_o']),
  // Interview
  ProblemKind('architecture', 'System design', ProblemGroup.interview,
      type: RoomType.architecture, related: ['blueprint', 'api', 'concurrency']),
  ProblemKind('blueprint', 'OOP design', ProblemGroup.interview,
      type: RoomType.blueprint, related: ['architecture', 'ai_review']),
  ProblemKind('story', 'Behavioral', ProblemGroup.interview,
      type: RoomType.story, related: ['ai_review', 'break_it']),
  ProblemKind('ai_review', 'AI code review', ProblemGroup.interview,
      type: RoomType.aiReview, related: ['spot_bug', 'break_it']),
  ProblemKind('break_it', 'Break it', ProblemGroup.interview,
      type: RoomType.breakIt, related: ['spot_bug', 'ai_review']),
  // Quick fire
  ProblemKind('big_o', 'Big-O', ProblemGroup.quick, type: RoomType.bigO, related: ['predict_output', 'arrays']),
  ProblemKind('predict_output', 'Predict output', ProblemGroup.quick,
      type: RoomType.predictOutput, related: ['lang_trivia', 'spot_bug']),
  ProblemKind('spot_bug', 'Spot the bug', ProblemGroup.quick,
      type: RoomType.spotBug, related: ['predict_output', 'ai_review']),
  ProblemKind('sql', 'SQL', ProblemGroup.quick, type: RoomType.sql, related: ['api', 'security']),
  ProblemKind('git_linux', 'Git & Linux', ProblemGroup.quick, type: RoomType.gitLinux, related: ['security', 'api']),
  ProblemKind('security', 'Security', ProblemGroup.quick, type: RoomType.security, related: ['sql', 'api']),
  ProblemKind('api', 'APIs & networking', ProblemGroup.quick,
      type: RoomType.api, related: ['architecture', 'security']),
  ProblemKind('concurrency', 'Concurrency', ProblemGroup.quick,
      type: RoomType.concurrency, related: ['lang_trivia', 'architecture']),
  ProblemKind('lang_trivia', 'Language trivia', ProblemGroup.quick,
      type: RoomType.langTrivia, related: ['predict_output', 'concurrency']),
];

final Map<String, ProblemKind> _byId = {for (final k in problemKinds) k.id: k};
ProblemKind? problemKind(String id) => _byId[id];

/// The kind a room belongs to (null for bosses and unknown code skills).
ProblemKind? kindOf(Room r) {
  for (final k in problemKinds) {
    if (k.matches(r)) return k;
  }
  return null;
}

/// What a run will draw from: the kinds the player picked, plus the related
/// kinds added because too few rooms matched.
class ProblemPlan {
  const ProblemPlan({required this.allowed, required this.added, required this.matched, required this.total});

  /// Null means every room (Random).
  final Set<String>? allowed;

  /// Related kinds added to fill the run, in the order they were added.
  final List<ProblemKind> added;

  /// Rooms that match the player's own picks.
  final int matched;

  /// Rooms the run can draw from, after filling.
  final int total;

  bool allows(Room r) {
    if (allowed == null) return true;
    final k = kindOf(r);
    return k != null && allowed!.contains(k.id);
  }
}

/// Plans a run from [picked] (null = Random) over the [usable] rooms (those
/// that fit the language and can run here). When fewer than [need] rooms
/// match, related kinds are added one at a time, closest first: the picks'
/// related kinds, then theirs, then the rest of the picked groups, then
/// anything left.
ProblemPlan planProblems(Set<String>? picked, List<Room> usable, {int need = 12}) {
  final counts = <String, int>{};
  for (final r in usable) {
    final k = kindOf(r);
    if (k != null) counts[k.id] = (counts[k.id] ?? 0) + 1;
  }
  if (picked == null || picked.isEmpty) {
    final all = counts.values.fold(0, (a, b) => a + b);
    return ProblemPlan(allowed: null, added: const [], matched: all, total: all);
  }
  final allowed = {...picked.where(_byId.containsKey)};
  int count() => allowed.fold(0, (a, id) => a + (counts[id] ?? 0));
  final matched = count();
  final added = <ProblemKind>[];

  // Breadth-first over the related lists.
  final order = <String>[];
  final queue = [...allowed];
  final seen = {...allowed};
  while (queue.isNotEmpty) {
    for (final next in _byId[queue.removeAt(0)]!.related) {
      if (seen.add(next)) {
        order.add(next);
        queue.add(next);
      }
    }
  }
  final groups = {for (final id in allowed) _byId[id]!.group};
  order
    ..addAll([for (final k in problemKinds) if (!seen.contains(k.id) && groups.contains(k.group)) k.id])
    ..addAll([for (final k in problemKinds) if (!seen.contains(k.id) && !groups.contains(k.group)) k.id]);

  for (final id in order) {
    if (count() >= need) break;
    if (allowed.contains(id) || (counts[id] ?? 0) == 0) continue;
    allowed.add(id);
    added.add(_byId[id]!);
  }
  return ProblemPlan(allowed: allowed, added: added, matched: matched, total: count());
}

/// Saved form of the picks: null (Random) is stored as no value.
List<String>? encodePicks(Set<String>? picked) => picked == null ? null : (picked.toList()..sort());
Set<String>? decodePicks(List<String>? saved) {
  final ids = {...?saved?.where(_byId.containsKey)};
  return ids.isEmpty ? null : ids;
}

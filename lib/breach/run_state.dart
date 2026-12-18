import 'dart:math';

import 'problem_filter.dart';
import 'room.dart';

enum Difficulty {
  easy('EASY', 5, 0.30, 3, 0.75, 'Warm-ups, 5 lives, cheap Merchant'),
  normal('NORMAL', 3, 0.45, 3, 1.0, 'Interview level, 3 lives'),
  hard('HARD', 2, 0.60, 2, 1.3, 'More code, 2 lives, 2 submits, pricey Merchant');

  const Difficulty(this.label, this.lives, this.codeShare, this.submits, this.priceMult, this.blurb);
  final String label;
  final int lives;
  final double codeShare;
  final int submits;
  final double priceMult;
  final String blurb;
}

/// Merchant stock (plan section 7).
enum Item {
  nudge('Nudge', 15, 'A one-line hint for this room'),
  revealTest('Reveal a test', 20, 'Shows a hidden test case (code rooms)'),
  pseudocode('Pseudocode', 40, 'The steps in plain English (code rooms)'),
  fiftyFifty('50/50', 25, 'Removes half the wrong choices'),
  halfCode('Half the code', 80, 'The first half of the solution, typed in (code rooms)'),
  extraSubmit('Extra submit', 30, '+1 submit in a code room'),
  extraLife('Extra life', 100, '+1 life, right away'),
  skip('Skip room', 150, 'Pass any room with no reward and no damage');

  const Item(this.label, this.basePrice, this.description);
  final String label;
  final int basePrice;
  final String description;
}

enum Outcome { cleared, missed, skipped }

class RoomResult {
  RoomResult({
    required this.room,
    required this.outcome,
    this.credits = 0,
    this.bonuses = const [],
    this.picked = const {},
  });
  final Room room;
  final Outcome outcome;
  final int credits;

  /// Lines like "Clarify bonus +10" for the result panel.
  final List<String> bonuses;

  /// What the player picked (choice rooms), for the review list.
  final Set<int> picked;
}

class RunConfig {
  const RunConfig({required this.language, required this.difficulty, required this.codeLanguages, this.problems});
  final String language;
  final Difficulty difficulty;

  /// Problem kinds picked on the setup screen (ids from [problemKinds]);
  /// null means Random (every kind).
  final Set<String>? problems;

  /// Languages that can actually run here; code rooms need [language] in it.
  final Set<String> codeLanguages;
  bool get codeRooms => codeLanguages.contains(language);
}

/// A run in progress: the rooms on each floor, lives, Credits, items.
class RunState {
  RunState._(this.config, this.floors, this.boss, this.rng)
      : lives = config.difficulty.lives;

  /// A run with hand-picked rooms (tests and screenshots).
  RunState.fromRooms(this.config, this.floors, this.boss, {Random? rng})
      : rng = rng ?? Random(1),
        lives = config.difficulty.lives;

  static const floorSizes = [3, 4, 5];
  static const bossBonus = 100;

  final RunConfig config;
  final List<List<Room>> floors;
  final Room boss;
  final Random rng;

  int floor = 0;
  int room = 0;
  bool inBoss = false;
  int bossStage = 0;
  bool won = false;

  int lives;
  int credits = 0;
  int earned = 0; // total Credits earned this run (becomes XP)
  int streak = 0;
  final Map<Item, int> inventory = {};

  /// Related kinds added because too few rooms matched the picks.
  List<ProblemKind> filled = const [];
  final List<RoomResult> results = [];
  List<Item> stock = const [];

  bool get over => lives <= 0 || won;
  int get totalRooms => floors.fold(0, (a, f) => a + f.length);
  int get cleared => results.where((r) => r.outcome == Outcome.cleared).length;
  int get missedCount => results.where((r) => r.outcome == Outcome.missed).length;

  Room get current => inBoss ? boss.stages[bossStage] : floors[floor][room];

  double get multiplier => streak >= 5 ? 2.0 : (streak >= 3 ? 1.5 : 1.0);

  int priceOf(Item item) =>
      (item.basePrice * config.difficulty.priceMult * pow(1.25, inBoss ? 3 : floor)).round();

  int owned(Item i) => inventory[i] ?? 0;

  bool use(Item i) {
    if (owned(i) == 0) return false;
    inventory[i] = owned(i) - 1;
    return true;
  }

  bool buy(Item i) {
    final price = priceOf(i);
    if (credits < price) return false;
    credits -= price;
    if (i == Item.extraLife) {
      lives++;
    } else {
      inventory[i] = owned(i) + 1;
    }
    return true;
  }

  /// Rolls the Merchant's offer for the next visit.
  void restock() {
    final all = List.of(Item.values)..shuffle(rng);
    stock = all.take(5).toList()..sort((a, b) => a.index - b.index);
  }

  /// Applies the outcome of the current room and returns its result.
  RoomResult resolve({
    required bool correct,
    bool skipped = false,
    Set<int> picked = const {},
    int clarifyBonus = 0,
    int complexityBonus = 0,
    bool firstTry = false,
  }) {
    final r = current;
    RoomResult result;
    if (skipped) {
      result = RoomResult(room: r, outcome: Outcome.skipped, picked: picked);
    } else if (!correct) {
      lives--;
      streak = 0;
      // Bonuses earned before the miss (clarify) still count.
      final keep = clarifyBonus;
      credits += keep;
      earned += keep;
      result = RoomResult(
        room: r,
        outcome: Outcome.missed,
        credits: keep,
        bonuses: [if (keep > 0) 'Clarify bonus +$keep'],
        picked: picked,
      );
    } else {
      streak++;
      final base = r.type.baseCredits(r.difficulty);
      final first = firstTry ? 15 : 0;
      final sum = base + clarifyBonus + complexityBonus + first;
      final total = (sum * multiplier).round();
      credits += total;
      earned += total;
      result = RoomResult(
        room: r,
        outcome: Outcome.cleared,
        credits: total,
        picked: picked,
        bonuses: [
          'Room cleared +$base',
          if (clarifyBonus > 0) 'Clarify bonus +$clarifyBonus',
          if (complexityBonus > 0) 'Complexity bonus +$complexityBonus',
          if (first > 0) 'First-try pass +$first',
          if (multiplier > 1) 'Streak ×${multiplier == 2 ? '2' : '1.5'}',
        ],
      );
    }
    results.add(result);
    return result;
  }

  /// Moves to the next room. Returns true if a new floor (or the boss) begins.
  bool advance() {
    if (inBoss) {
      bossStage++;
      if (bossStage >= boss.stages.length) {
        won = lives > 0;
        if (won) {
          credits += bossBonus;
          earned += bossBonus;
        }
      }
      return false;
    }
    room++;
    if (room < floors[floor].length) return false;
    room = 0;
    floor++;
    if (floor >= floors.length) {
      floor = floors.length - 1;
      inBoss = true;
      bossStage = 0;
    }
    return true;
  }

  String get positionLabel => inBoss
      ? 'BOSS  ·  STAGE ${bossStage + 1} / ${boss.stages.length}'
      : 'FLOOR ${floor + 1} / ${floors.length}  ·  ROOM ${room + 1} / ${floors[floor].length}';

  /// Rooms (not bosses) a run in [config] could use: they fit the language,
  /// and code rooms only when the code can run here.
  static List<Room> usable(RunConfig config, List<Room> bank) => [
        for (final x in bank)
          if (x.type != RoomType.boss && x.fits(config.language) && (x.type != RoomType.code || config.codeRooms)) x,
      ];

  /// Which rooms a run in [config] draws from.
  static ProblemPlan plan(RunConfig config, List<Room> bank) =>
      planProblems(config.problems, usable(config, bank), need: floorSizes.fold(0, (a, b) => a + b));

  /// Builds a run from the room bank (plan section 3–4).
  static RunState generate(RunConfig config, List<Room> bank, {Random? rng}) {
    final r = rng ?? Random();
    final lang = config.language;
    final plan = RunState.plan(config, bank);
    final rooms = [for (final x in usable(config, bank)) if (plan.allows(x)) x];
    final codePool = [for (final x in rooms) if (x.type == RoomType.code) x]..shuffle(r);
    final otherPool = [for (final x in rooms) if (x.type != RoomType.code) x]..shuffle(r);
    // Only code picked: every room is code. No code picked: none is.
    final codeShare = codePool.isEmpty
        ? 0.0
        : otherPool.isEmpty
            ? 1.0
            : config.difficulty.codeShare;
    final used = <String>{};

    Room? take(List<Room> pool, bool Function(Room) want) {
      for (final x in pool) {
        if (!used.contains(x.id) && want(x)) {
          used.add(x.id);
          return x;
        }
      }
      return null;
    }

    final floors = <List<Room>>[];
    var prevQuick = true;
    for (final (f, size) in floorSizes.indexed) {
      final rooms = <Room>[];
      for (var i = 0; i < size; i++) {
        Room? next;
        if (r.nextDouble() < codeShare) {
          bool level(Room x) => switch (f) {
                0 => x.difficulty <= (config.difficulty == Difficulty.hard ? 2 : 1),
                1 => x.difficulty <= 2,
                // Easy runs never get the hardest (difficulty 3) problems.
                _ => config.difficulty == Difficulty.easy ? x.difficulty <= 2 : x.difficulty >= 2,
              };
          next = take(codePool, level) ?? take(codePool, (_) => true);
        }
        next ??= take(otherPool, (x) => (prevQuick ? !x.type.isQuick : true) && x.difficulty <= f + 1) ??
            take(otherPool, (x) => x.difficulty <= f + 1) ??
            take(otherPool, (_) => true) ??
            take(codePool, (_) => true);
        if (next == null) break;
        prevQuick = next.type.isQuick || next.type == RoomType.code;
        rooms.add(next);
      }
      if (rooms.isNotEmpty) floors.add(rooms);
    }

    final bosses = [
      for (final x in bank)
        if (x.type == RoomType.boss && x.fits(lang) && (!x.hasCode || config.codeRooms)) x,
    ]..shuffle(r);
    // The boss whose stages best match the picks: a stage of a picked kind
    // counts 1, one from the same group (Coding, Interview, Quick fire) 0.5.
    // On Hard, with code, the Mock Interview wins ties.
    final groups = {for (final id in plan.allowed ?? const <String>{}) problemKind(id)!.group};
    double stageFit(Room s) => plan.allows(s) ? 1 : (groups.contains(kindOf(s)?.group) ? 0.5 : 0);
    double fit(Room b) => b.stages.fold(0.0, (a, s) => a + stageFit(s)) / max(1, b.stages.length);
    bosses.sort((a, b) {
      final c = fit(b).compareTo(fit(a));
      if (c != 0 || config.difficulty != Difficulty.hard) return c;
      return (b.hasCode ? 1 : 0) - (a.hasCode ? 1 : 0);
    });
    if (floors.isEmpty || bosses.isEmpty) {
      throw StateError('Not enough rooms for a run.');
    }
    return RunState._(config, floors, bosses.first, r)
      ..filled = plan.added
      ..restock();
  }
}

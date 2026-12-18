import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:breach_run/breach/problem_filter.dart';
import 'package:breach_run/breach/room.dart';
import 'package:breach_run/breach/run_state.dart';

import 'breach_test.dart' show loadRooms;

RunConfig cfg(Set<String>? picks, {Difficulty d = Difficulty.normal, Set<String> code = const {'python', 'cpp'}}) =>
    RunConfig(language: 'python', difficulty: d, codeLanguages: code, problems: picks);

List<Room> roomsOf(RunState run) => [for (final f in run.floors) ...f];

void main() {
  final bank = loadRooms();

  test('every room has a kind, and every related id exists', () {
    for (final r in bank) {
      if (r.type == RoomType.boss) continue;
      expect(kindOf(r), isNotNull, reason: '${r.id} (${r.skill})');
    }
    for (final k in problemKinds) {
      for (final id in k.related) {
        expect(problemKind(id), isNotNull, reason: '${k.id} -> $id');
      }
    }
  });

  test('Random uses every kind and adds nothing', () {
    final plan = RunState.plan(cfg(null), bank);
    expect(plan.allowed, isNull);
    expect(plan.added, isEmpty);
    expect(plan.total, RunState.usable(cfg(null), bank).length);
  });

  test('a wide pick only uses the picked kinds', () {
    final picks = {'dp', 'graphs', 'trees'};
    final plan = RunState.plan(cfg(picks), bank);
    expect(plan.added, isEmpty);
    for (final seed in [1, 2, 3, 4, 5]) {
      final run = RunState.generate(cfg(picks), bank, rng: Random(seed));
      expect(run.filled, isEmpty);
      final rooms = roomsOf(run);
      expect(rooms.length, 12);
      for (final r in rooms) {
        expect(picks, contains(kindOf(r)!.id), reason: r.id);
      }
      // Only code picked: the boss with a code stage.
      expect(run.boss.id, 'boss-mock');
    }
  });

  test('a narrow pick is filled with related problems first', () {
    final plan = RunState.plan(cfg({'story'}), bank);
    expect(plan.matched, 4);
    // Behavioral -> AI code review, Break it (its related kinds) first.
    expect(plan.added.take(2).map((k) => k.id), ['ai_review', 'break_it']);
    expect(plan.total, greaterThanOrEqualTo(12));
    final run = RunState.generate(cfg({'story'}), bank, rng: Random(7));
    expect(roomsOf(run).length, 12);
    expect(run.filled, isNotEmpty);
    for (final r in roomsOf(run)) {
      expect(plan.allowed, contains(kindOf(r)!.id), reason: r.id);
    }
    expect(roomsOf(run).where((r) => r.type == RoomType.story).length, 4);
  });

  test('a mixed pick still fills 12 rooms when one side runs out', () {
    // 4 behavioral rooms + plenty of trees: the run keeps going with code.
    for (final seed in [1, 2, 3]) {
      final run = RunState.generate(cfg({'story', 'trees'}), bank, rng: Random(seed));
      expect(roomsOf(run).length, 12, reason: 'seed $seed');
      expect(run.filled, isEmpty);
    }
  });

  test('without a compiler, code picks are filled with other rooms', () {
    final c = cfg({'dp'}, code: const {});
    final plan = RunState.plan(c, bank);
    expect(plan.matched, 0);
    final run = RunState.generate(c, bank, rng: Random(2));
    expect(roomsOf(run).length, 12);
    expect(roomsOf(run).any((r) => r.type == RoomType.code), isFalse);
    expect(run.boss.hasCode, isFalse);
  });

  test('the boss matches the picks', () {
    expect(RunState.generate(cfg({'architecture', 'blueprint', 'api'}), bank, rng: Random(1)).boss.id, 'boss-scale');
    expect(
        RunState.generate(cfg({'big_o', 'predict_output', 'spot_bug', 'sql'}), bank, rng: Random(1)).boss.id, 'boss-lru');
  });

  test('picks save and load', () {
    expect(encodePicks(null), isNull);
    expect(decodePicks(null), isNull);
    expect(decodePicks(const []), isNull);
    expect(decodePicks(encodePicks({'sql', 'dp'})), {'sql', 'dp'});
    expect(decodePicks(const ['gone', 'sql']), {'sql'});
  });
}

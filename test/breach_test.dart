import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:secplus_game/breach/code_runner.dart';
import 'package:secplus_game/breach/room.dart';
import 'package:secplus_game/breach/run_state.dart';

List<Room> loadRooms() => [
      for (final f in Directory('assets/breach').listSync().whereType<File>().where((f) => f.path.endsWith('.json')))
        for (final j in jsonDecode(f.readAsStringSync()) as List) Room.fromJson(Map<String, dynamic>.from(j as Map)),
    ];

void main() {
  test('all Breach content parses', () {
    final rooms = loadRooms();
    // 74 hand-written rooms + 103 algorithm rooms (assets/breach/algo_rooms.json).
    expect(rooms.length, 177);
    expect(rooms.map((r) => r.id).toSet().length, rooms.length);
    final bosses = rooms.where((r) => r.type == RoomType.boss).toList();
    expect(bosses.length, 3);
    for (final b in bosses) {
      expect(b.stages, isNotEmpty);
    }
    // Every code room with Clarify hides its rules behind a shorter brief.
    final codeRooms = [
      for (final r in rooms) ...[r, ...r.stages],
    ].where((r) => r.type == RoomType.code && r.clarify != null);
    expect(codeRooms.length, 112);
    for (final r in codeRooms) {
      expect(r.brief, isNotNull, reason: r.id);
      expect(r.brief!.length, lessThan(r.prompt.length), reason: r.id);
      expect(r.clarifyWhy, isNotNull, reason: r.id);
      expect(r.clarify!.choices.length, 4, reason: r.id);
      expect(r.langs.keys.toSet(), {'python', 'cpp'}, reason: r.id);
      expect(r.tests.where((t) => !t.hidden), isNotEmpty, reason: r.id);
    }
  });

  test('runs generate for every language and difficulty', () {
    final rooms = loadRooms();
    for (final lang in ['python', 'cpp']) {
      for (final d in Difficulty.values) {
        for (final code in [<String>{}, {'python', 'cpp'}]) {
          final run = RunState.generate(RunConfig(language: lang, difficulty: d, codeLanguages: code), rooms, rng: Random(3));
          expect(run.floors.length, 3);
          expect(run.totalRooms, 12);
          expect(run.lives, d.lives);
          final all = [...run.floors.expand((f) => f), ...run.boss.stages];
          expect(all.every((r) => r.fits(lang)), isTrue);
          if (code.isEmpty) expect(all.any((r) => r.type == RoomType.code), isFalse);
        }
      }
    }
  });

  test('easy runs never draw difficulty-3 code rooms', () {
    final rooms = loadRooms();
    for (var seed = 0; seed < 40; seed++) {
      final run = RunState.generate(
          const RunConfig(language: 'python', difficulty: Difficulty.easy, codeLanguages: {'python', 'cpp'}), rooms,
          rng: Random(seed));
      final code = run.floors.expand((f) => f).where((r) => r.type == RoomType.code);
      expect(code.every((r) => r.difficulty <= 2), isTrue, reason: 'seed $seed');
    }
  });

  test('credits, streak, lives and the Merchant', () {
    final run = RunState.generate(
        const RunConfig(language: 'python', difficulty: Difficulty.normal, codeLanguages: {}), loadRooms(),
        rng: Random(1));
    final r1 = run.resolve(correct: true);
    expect(r1.credits, run.floors[0][0].type.baseCredits(1));
    run.advance();
    run.resolve(correct: false);
    expect(run.lives, 2);
    expect(run.streak, 0);
    run.credits = 500;
    expect(run.buy(Item.extraLife), isTrue);
    expect(run.lives, 3);
    expect(run.buy(Item.skip), isTrue);
    expect(run.owned(Item.skip), 1);
  });

  group('code runner (needs Python and a C++ compiler on this PC)', () {
    late Set<String> langs;
    setUpAll(() async => langs = await CodeRunner.available());

    for (final lang in ['python', 'cpp']) {
      test('$lang: solution passes, starter fails, bad code reports errors', () async {
        if (!langs.contains(lang)) {
          markTestSkipped('$lang not installed');
          return;
        }
        final room = loadRooms().firstWhere((r) => r.id == 'code-two-sum');
        final l = room.langs[lang]!;
        final good = await CodeRunner.run(language: lang, userCode: l.solution, lang: l, tests: room.tests);
        expect(good.allPassed, isTrue, reason: good.compileError ?? good.outcomes.map((o) => '${o.actual}|${o.error}').join(';'));
        final bad = await CodeRunner.run(language: lang, userCode: l.starter, lang: l, tests: room.tests);
        expect(bad.allPassed, isFalse);
        final broken = await CodeRunner.run(language: lang, userCode: 'this is not code', lang: l, tests: room.tests);
        expect(broken.allPassed, isFalse);
        if (lang == 'cpp') expect(broken.compileError, isNotNull);
      }, timeout: const Timeout(Duration(minutes: 2)));
    }

    test('infinite loop hits the time limit', () async {
      if (!langs.contains('python')) return;
      final room = loadRooms().firstWhere((r) => r.id == 'code-sum-evens');
      final l = room.langs['python']!;
      final rep = await CodeRunner.run(
          language: 'python', userCode: 'def sum_evens(nums):\n    while True:\n        pass\n', lang: l, tests: room.tests.take(1).toList());
      expect(rep.allPassed, isFalse);
      expect(rep.outcomes.first.error, contains('Time limit'));
    }, timeout: const Timeout(Duration(minutes: 1)));
  });
}

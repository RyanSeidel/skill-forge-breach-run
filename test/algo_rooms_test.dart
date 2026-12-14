// Runs the algorithm rooms (assets/breach/algo_rooms.json) through the app's real
// CodeRunner. tool/breach/verify_algos.py checks every room in both languages;
// this makes sure the app builds and runs them the same way.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:secplus_game/breach/code_runner.dart';
import 'package:secplus_game/breach/room.dart';

void main() {
  final rooms = [
    for (final j in jsonDecode(File('assets/breach/algo_rooms.json').readAsStringSync()) as List)
      Room.fromJson(Map<String, dynamic>.from(j as Map)),
  ];
  late Set<String> langs;
  setUpAll(() async => langs = await CodeRunner.available());

  Future<String?> check(Room room, String lang) async {
    final l = room.langs[lang]!;
    final rep = await CodeRunner.run(language: lang, userCode: l.solution, lang: l, tests: room.tests);
    if (rep.allPassed) return null;
    return '${room.id} [$lang]: ${rep.compileError ?? rep.outcomes.where((o) => !o.passed).map((o) => '${o.actual}|${o.error}').join('; ')}';
  }

  test('every algorithm room: the Python solution passes in the app runner', () async {
    if (!langs.contains('python')) return markTestSkipped('python not installed');
    final bad = <String>[];
    for (final r in rooms) {
      final e = await check(r, 'python');
      if (e != null) bad.add(e);
    }
    expect(bad, isEmpty);
  }, timeout: const Timeout(Duration(minutes: 10)));

  test('a sample of algorithm rooms: the C++ solution passes in the app runner', () async {
    if (!langs.contains('cpp')) return markTestSkipped('C++ compiler not installed');
    const sample = [
      'algo-copy-random-list', 'algo-clone-graph', 'algo-lru-cache', 'algo-build-tree',
      'algo-n-queens', 'algo-pow-x-n', 'algo-reverse-bits', 'algo-edit-distance',
    ];
    final bad = <String>[];
    for (final id in sample) {
      final e = await check(rooms.firstWhere((r) => r.id == id), 'cpp');
      if (e != null) bad.add(e);
    }
    expect(bad, isEmpty);
  }, timeout: const Timeout(Duration(minutes: 10)));
}

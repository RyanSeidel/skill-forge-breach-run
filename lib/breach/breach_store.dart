import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:forge_ui/forge_ui.dart' show Stat;
import 'run_state.dart';

class RunRecord {
  const RunRecord({
    required this.date,
    required this.language,
    required this.difficulty,
    required this.won,
    required this.floor,
    required this.cleared,
    required this.missed,
    required this.xp,
  });

  final DateTime date;
  final String language;
  final String difficulty;
  final bool won;

  /// Floor reached (1–3), or 4 for the boss.
  final int floor;
  final int cleared, missed, xp;

  Map<String, dynamic> toJson() => {
        'date': date.toIso8601String(),
        'language': language,
        'difficulty': difficulty,
        'won': won,
        'floor': floor,
        'cleared': cleared,
        'missed': missed,
        'xp': xp,
      };

  static RunRecord fromJson(Map<String, dynamic> j) => RunRecord(
        date: DateTime.tryParse('${j['date']}') ?? DateTime(2000),
        language: '${j['language']}',
        difficulty: '${j['difficulty']}',
        won: j['won'] == true,
        floor: (j['floor'] as num? ?? 1).toInt(),
        cleared: (j['cleared'] as num? ?? 0).toInt(),
        missed: (j['missed'] as num? ?? 0).toInt(),
        xp: (j['xp'] as num? ?? 0).toInt(),
      );
}

/// Breach Run progress, kept apart from Security+ progress:
/// run history, total XP, accuracy per skill, and missed room IDs.
class BreachStore extends ChangeNotifier {
  BreachStore._();
  static final instance = BreachStore._();

  static const _k = 'breach.v1';

  List<RunRecord> runs = [];
  int totalXp = 0;
  Map<String, Stat> skills = {};
  Set<String> missed = {};

  int get wins => runs.where((r) => r.won).length;
  int get bestFloor => runs.fold(0, (a, r) => r.floor > a ? r.floor : a);
  int get level => 1 + totalXp ~/ 500;

  Future<void> load() async {
    try {
      final p = await SharedPreferences.getInstance();
      final raw = p.getString(_k);
      if (raw == null) return;
      final j = jsonDecode(raw) as Map<String, dynamic>;
      runs = [for (final r in j['runs'] as List? ?? const []) RunRecord.fromJson(Map<String, dynamic>.from(r as Map))];
      totalXp = (j['xp'] as num? ?? 0).toInt();
      missed = {for (final m in j['missed'] as List? ?? const []) '$m'};
      skills = {
        for (final e in (j['skills'] as Map? ?? const {}).entries)
          '${e.key}': Stat()
            ..correct = (e.value['c'] as num).toInt()
            ..total = (e.value['t'] as num).toInt(),
      };
    } catch (e) {
      debugPrint('Breach progress load failed: $e');
    }
    notifyListeners();
  }

  Future<void> record(RunState run) async {
    for (final r in run.results) {
      if (r.outcome == Outcome.skipped) continue;
      final s = skills.putIfAbsent(r.room.skill, Stat.new);
      s.total++;
      if (r.outcome == Outcome.cleared) {
        s.correct++;
        missed.remove(r.room.id);
      } else {
        missed.add(r.room.id);
      }
    }
    totalXp += run.earned;
    runs.add(RunRecord(
      date: DateTime.now(),
      language: run.config.language,
      difficulty: run.config.difficulty.label,
      won: run.won,
      floor: run.inBoss ? 4 : run.floor + 1,
      cleared: run.cleared,
      missed: run.missedCount,
      xp: run.earned,
    ));
    if (runs.length > 200) runs = runs.sublist(runs.length - 200);
    await _save();
  }

  Future<void> reset() async {
    runs = [];
    totalXp = 0;
    skills = {};
    missed = {};
    await _save();
  }

  Future<void> _save() async {
    notifyListeners();
    try {
      final p = await SharedPreferences.getInstance();
      await p.setString(
        _k,
        jsonEncode({
          'runs': [for (final r in runs) r.toJson()],
          'xp': totalXp,
          'missed': missed.toList(),
          'skills': {for (final e in skills.entries) e.key: {'c': e.value.correct, 't': e.value.total}},
        }),
      );
    } catch (e) {
      debugPrint('Breach progress save failed: $e');
    }
  }
}

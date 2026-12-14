import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

import 'room.dart';

/// Every Breach Run room from every .json file in assets/breach/.
class RoomBank {
  RoomBank._();
  static final instance = RoomBank._();

  List<Room> _all = const [];
  Map<String, Room> _byId = const {};
  final List<String> problems = [];

  List<Room> get all => _all;
  Room? byId(String id) => _byId[id];

  Future<void> load() async {
    final manifest = await AssetManifest.loadFromAssetBundle(rootBundle);
    final files = manifest
        .listAssets()
        .where((p) => p.startsWith('assets/breach/') && p.endsWith('.json'))
        .toList()
      ..sort();
    final list = <Room>[];
    final seen = <String>{};
    for (final file in files) {
      try {
        final data = jsonDecode(await rootBundle.loadString(file));
        if (data is! List) {
          problems.add('$file: top level is not a list');
          continue;
        }
        for (final (i, raw) in data.indexed) {
          try {
            final r = Room.fromJson(Map<String, dynamic>.from(raw as Map));
            if (seen.add(r.id)) {
              list.add(r);
            } else {
              problems.add('$file: duplicate id ${r.id}');
            }
          } catch (e) {
            problems.add('$file #$i: $e');
          }
        }
      } catch (e) {
        problems.add('$file: $e');
      }
    }
    if (kDebugMode && problems.isNotEmpty) {
      debugPrint('Breach room problems:\n  ${problems.join('\n  ')}');
    }
    _all = list;
    _byId = {
      for (final r in list) ...{r.id: r, for (final s in r.stages) s.id: s},
    };
  }
}

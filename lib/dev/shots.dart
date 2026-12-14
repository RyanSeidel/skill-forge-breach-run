import 'package:google_fonts/google_fonts.dart';
import 'package:material_ui/material_ui.dart';

import '../breach/code_runner.dart';
import '../breach/room.dart';
import '../breach/room_bank.dart';
import '../breach/run_state.dart';
import '../quiz/question_bank.dart';
import '../quiz/scoring.dart';
import '../screens/breach/breach_home_screen.dart';
import '../screens/breach/code_room.dart';
import '../screens/breach/run_screen.dart';
import '../screens/hub_screen.dart';
import '../screens/main_menu_screen.dart';
import '../screens/quiz/test_screen.dart';
import '../themes/themes.dart';
import '../widgets/code_block.dart';

/// Screenshot mode, only in builds made with --dart-define=SHOTS=true.
/// Opens one screen with sample data: ?shot=merchant&theme=forest
const shotsEnabled = bool.fromEnvironment('SHOTS');

Future<Widget> buildShot() async {
  final q = Uri.base.queryParameters;
  ThemeController.current.value = GameThemes.byId(q['theme'] ?? 'neon');
  await QuestionBank.instance.load();
  await RoomBank.instance.load();
  await GoogleFonts.pendingFonts([
    for (final t in GameThemes.all) ...t.fonts,
    CodeBlock.style(14, Colors.white),
  ]);

  Room room(String id) => RoomBank.instance.byId(id)!;
  final lang = q['lang'] ?? 'python';
  final config = RunConfig(language: lang, difficulty: Difficulty.normal, codeLanguages: const {'python', 'cpp'});
  RunState demo(List<String> first) {
    final run = RunState.fromRooms(
      config,
      [
        [for (final id in first) room(id)],
        [room('ar-cache'), room('st-disagree'), room('sql-having'), room('bp-parking')],
        [room('code-max-subarray'), room('bi-second'), room('cc-race'), room('ai-path'), room('api-401')],
      ],
      room('boss-lru'),
    );
    run
      ..credits = 145
      ..earned = 210
      ..streak = 3
      ..inventory[Item.nudge] = 1
      ..inventory[Item.skip] = 1
      ..restock();
    return run;
  }

  switch (q['shot']) {
    case 'hub':
      return const HubScreen();
    case 'security':
      return const MainMenuScreen();
    case 'quiz':
      // ?shot=quiz&q=p1-096 opens a test on that question (default: the longest one).
      final all = QuestionBank.instance.all;
      final first = q['q'] != null
          ? all.firstWhere((x) => x.id == q['q'])
          : all.reduce((a, b) => b.question.length > a.question.length ? b : a);
      return TestScreen(
        session: TestSession(questions: [first, ...all.where((x) => x != first).take(9)], mode: TestMode.practice),
      );
    case 'breach':
      return const BreachHomeScreen(demoLanguages: {'python', 'cpp'});
    case 'intro':
      return RunScreen(run: demo(['ai-dupes', 'code-two-sum', 'sql-having']));
    case 'choice':
      return RunScreen(run: demo(['ai-dupes', 'code-two-sum', 'sql-having']), phase: RunPhase.room);
    case 'spot':
      return RunScreen(run: demo(['sb-py-bsearch', 'code-two-sum', 'sql-having']), phase: RunPhase.room);
    case 'clarify':
      return RunScreen(run: demo(['code-two-sum', 'ai-dupes', 'sql-having']), phase: RunPhase.room, demoCodeStep: CodeStep.clarify);
    case 'code':
      final r = room('code-two-sum');
      final l = r.langs[lang]!;
      final hidden = r.tests.where((t) => t.hidden).toList();
      return RunScreen(
        run: demo(['code-two-sum', 'ai-dupes', 'sql-having']),
        phase: RunPhase.room,
        demoCodeStep: CodeStep.code,
        demoCode: l.solution,
        demoReport: RunReport(outcomes: [
          for (final t in r.tests.where((t) => !t.hidden)) TestOutcome(test: t, passed: true, actual: t.expected),
          TestOutcome(test: hidden.first, passed: true, actual: hidden.first.expected),
          TestOutcome(test: hidden.last, passed: true, actual: hidden.last.expected),
        ]),
      );
    case 'result':
      final run = demo(['ai-dupes', 'code-two-sum', 'sql-having']);
      return RunScreen(
        run: run,
        phase: RunPhase.result,
        demoResult: RoomResult(
          room: room('ai-dupes'),
          outcome: Outcome.cleared,
          credits: 23,
          picked: {1},
          bonuses: const ['Room cleared +15', 'Streak ×1.5'],
        ),
      );
    case 'missed':
      final run = demo(['sb-py-bsearch', 'code-two-sum', 'sql-having'])..lives = 2;
      return RunScreen(
        run: run,
        phase: RunPhase.result,
        demoResult: RoomResult(room: room('sb-py-bsearch'), outcome: Outcome.missed, picked: {5}),
      );
    case 'merchant':
      final run = demo(['ai-dupes', 'code-two-sum', 'sql-having'])
        ..stock = [Item.nudge, Item.revealTest, Item.halfCode, Item.extraLife, Item.skip];
      return RunScreen(run: run, phase: RunPhase.merchant);
    case 'boss':
      final run = demo(['ai-dupes', 'code-two-sum', 'sql-having'])
        ..floor = 2
        ..inBoss = true;
      return RunScreen(run: run);
    case 'summary':
      final run = demo(['ai-dupes', 'code-two-sum', 'sql-having']);
      run
        ..floor = 1
        ..room = 2
        ..lives = 0;
      for (final (id, ok) in [('ai-dupes', true), ('code-two-sum', true), ('sql-having', false), ('ar-cache', true), ('st-disagree', false), ('sql-inner', false)]) {
        run.results.add(RoomResult(room: room(id), outcome: ok ? Outcome.cleared : Outcome.missed, credits: ok ? 20 : 0));
      }
      return RunScreen(run: run, phase: RunPhase.summary);
    default:
      return const HubScreen();
  }
}

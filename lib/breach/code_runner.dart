import 'room.dart';
import 'code_runner_stub.dart' if (dart.library.io) 'code_runner_io.dart' as impl;

class TestOutcome {
  const TestOutcome({
    required this.test,
    required this.passed,
    required this.actual,
    this.error,
  });
  final CodeTest test;
  final bool passed;
  final String actual;
  final String? error;
}

class RunReport {
  const RunReport({this.outcomes = const [], this.compileError});
  final List<TestOutcome> outcomes;

  /// Compiler output when the code didn't build (C++), or a setup problem.
  final String? compileError;

  bool get allPassed => compileError == null && outcomes.isNotEmpty && outcomes.every((o) => o.passed);
  int get passed => outcomes.where((o) => o.passed).length;
}

/// Runs player code against a code room's tests with the compilers on
/// this computer. Only available in the desktop app.
abstract final class CodeRunner {
  /// Which languages can run here ('python', 'cpp', 'java'). Cached.
  static Future<Set<String>> available() => impl.available();

  static Future<RunReport> run({
    required String language,
    required String userCode,
    required CodeLang lang,
    required List<CodeTest> tests,
  }) =>
      impl.run(language: language, userCode: userCode, lang: lang, tests: tests);
}

/// Output comparison: ignore trailing spaces and blank lines at the end.
bool outputMatches(String actual, String expected) {
  String norm(String s) =>
      s.replaceAll('\r\n', '\n').split('\n').map((l) => l.trimRight()).join('\n').trim();
  return norm(actual) == norm(expected);
}

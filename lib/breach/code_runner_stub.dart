import 'code_runner.dart';
import 'room.dart';

/// Web build: no local compilers, so code rooms are left out of runs.
Future<Set<String>> available() async => const {};

Future<RunReport> run({
  required String language,
  required String userCode,
  required CodeLang lang,
  required List<CodeTest> tests,
}) async =>
    const RunReport(compileError: 'Running code needs the Windows app.');

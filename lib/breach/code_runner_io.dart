import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'code_runner.dart';
import 'room.dart';

const _timeLimit = Duration(seconds: 5);
const _compileLimit = Duration(seconds: 60);

List<String>? _python; // command + args that start Python
List<String>? _gpp; // g++ or clang++
String? _vcvars; // Visual Studio C++ setup script
Set<String>? _cache;

Future<bool> _works(String exe, List<String> args) async {
  try {
    final r = await Process.run(exe, args).timeout(const Duration(seconds: 8));
    return r.exitCode == 0;
  } catch (_) {
    return false;
  }
}

Future<Set<String>> available() async {
  if (_cache != null) return _cache!;
  final found = <String>{};

  for (final cand in [
    ['py', '-3'],
    ['python3'],
    ['python'],
  ]) {
    if (await _works(cand.first, [...cand.skip(1), '--version'])) {
      _python = cand;
      found.add('python');
      break;
    }
  }

  for (final c in ['g++', 'clang++']) {
    if (await _works(c, ['--version'])) {
      _gpp = [c];
      found.add('cpp');
      break;
    }
  }
  if (_gpp == null && Platform.isWindows) {
    _vcvars = await _findVcvars();
    if (_vcvars != null) found.add('cpp');
  }

  if (await _works('javac', ['-version']) && await _works('java', ['-version'])) {
    found.add('java');
  }
  return _cache = found;
}

Future<String?> _findVcvars() async {
  final vswhere = r'C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe';
  final roots = <String>[];
  try {
    if (File(vswhere).existsSync()) {
      final r = await Process.run(vswhere, ['-latest', '-property', 'installationPath']);
      final p = r.stdout.toString().trim();
      if (p.isNotEmpty) roots.add(p);
    }
  } catch (_) {}
  for (final ed in ['Community', 'Professional', 'Enterprise', 'BuildTools']) {
    roots.add('C:\\Program Files\\Microsoft Visual Studio\\2022\\$ed');
  }
  for (final root in roots) {
    final f = File('$root\\VC\\Auxiliary\\Build\\vcvars64.bat');
    if (f.existsSync()) return f.path;
  }
  return null;
}

Future<RunReport> run({
  required String language,
  required String userCode,
  required CodeLang lang,
  required List<CodeTest> tests,
}) async {
  await available();
  final dir = await Directory.systemTemp.createTemp('skillforge_');
  try {
    final source = '${lang.prelude}\n$userCode\n\n${lang.driver}\n';
    switch (language) {
      case 'python':
        if (_python == null) return const RunReport(compileError: 'Python was not found on this computer.');
        final file = File('${dir.path}${Platform.pathSeparator}main.py');
        await file.writeAsString(source);
        return await _runAll(tests, _python!.first, [..._python!.skip(1), file.path], dir.path);

      case 'cpp':
        final src = File('${dir.path}${Platform.pathSeparator}main.cpp');
        final exe = '${dir.path}${Platform.pathSeparator}main.exe';
        await src.writeAsString(source);
        final err = await _compileCpp(dir.path, src.path, exe);
        if (err != null) return RunReport(compileError: err);
        return await _runAll(tests, exe, const [], dir.path);

      default:
        return RunReport(compileError: '$language is not supported yet.');
    }
  } finally {
    unawaited(dir.delete(recursive: true).catchError((_) => dir));
  }
}

/// Returns compiler errors, or null when it built.
Future<String?> _compileCpp(String dir, String src, String exe) async {
  ProcessResult r;
  try {
    if (_gpp != null) {
      r = await Process.run(_gpp!.first, ['-O2', '-std=c++17', src, '-o', exe], workingDirectory: dir)
          .timeout(_compileLimit);
    } else if (_vcvars != null) {
      final bat = File('$dir\\build.bat');
      await bat.writeAsString('@echo off\r\n'
          'call "$_vcvars" >nul\r\n'
          'cl /nologo /EHsc /O2 /std:c++17 /W1 "$src" /Fe:"$exe" /Fo:"$dir\\\\"\r\n');
      r = await Process.run('cmd.exe', ['/d', '/c', bat.path], workingDirectory: dir).timeout(_compileLimit);
    } else {
      return 'No C++ compiler was found on this computer.';
    }
  } on TimeoutException {
    return 'The compiler took too long.';
  }
  if (r.exitCode == 0 && File(exe).existsSync()) return null;
  final out = '${r.stdout}\n${r.stderr}'
      .split('\n')
      .map((l) => l.replaceAll(src, 'main.cpp').trimRight())
      .where((l) => l.isNotEmpty && !l.endsWith('main.cpp'))
      .take(25)
      .join('\n');
  return out.isEmpty ? 'The code did not compile.' : out;
}

Future<RunReport> _runAll(List<CodeTest> tests, String exe, List<String> args, String dir) async {
  final outcomes = <TestOutcome>[];
  for (final t in tests) {
    outcomes.add(await _runOne(t, exe, args, dir));
  }
  return RunReport(outcomes: outcomes);
}

Future<TestOutcome> _runOne(CodeTest t, String exe, List<String> args, String dir) async {
  Process p;
  try {
    p = await Process.start(exe, args, workingDirectory: dir);
  } catch (e) {
    return TestOutcome(test: t, passed: false, actual: '', error: 'Could not start: $e');
  }
  final out = StringBuffer(), err = StringBuffer();
  // forEach futures complete even if the stream ends before we await them.
  final outDone = p.stdout.transform(utf8.decoder).forEach(out.write).catchError((_) {});
  final errDone = p.stderr.transform(utf8.decoder).forEach(err.write).catchError((_) {});
  p.stdin.write(t.input.endsWith('\n') ? t.input : '${t.input}\n');
  await p.stdin.close().catchError((_) {});
  int code;
  try {
    code = await p.exitCode.timeout(_timeLimit);
  } on TimeoutException {
    p.kill();
    return TestOutcome(test: t, passed: false, actual: out.toString(), error: 'Time limit (5s) exceeded. Infinite loop?');
  }
  await Future.wait([outDone, errDone]).timeout(const Duration(seconds: 2), onTimeout: () => const []);
  final actual = out.toString();
  if (code != 0) {
    final e = err.toString().trim().split('\n');
    return TestOutcome(
      test: t,
      passed: false,
      actual: actual,
      error: e.length > 8 ? e.sublist(e.length - 8).join('\n') : e.join('\n'),
    );
  }
  return TestOutcome(test: t, passed: outputMatches(actual, t.expected), actual: actual);
}

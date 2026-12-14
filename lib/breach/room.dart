/// Breach Run content: one room (a single challenge) read from JSON in
/// assets/breach/. See information/breach-run-plan.md section 11.
enum RoomType {
  code,
  architecture,
  aiReview,
  blueprint,
  story,
  breakIt,
  bigO,
  predictOutput,
  spotBug,
  sql,
  concurrency,
  langTrivia,
  api,
  gitLinux,
  security,
  boss;

  static RoomType parse(String s) => switch (s) {
        'code' => code,
        'architecture' => architecture,
        'ai_review' => aiReview,
        'blueprint' => blueprint,
        'story' => story,
        'break_it' => breakIt,
        'big_o' => bigO,
        'predict_output' => predictOutput,
        'spot_bug' => spotBug,
        'sql' => sql,
        'concurrency' => concurrency,
        'lang_trivia' => langTrivia,
        'api' => api,
        'git_linux' => gitLinux,
        'security' => security,
        'boss' => boss,
        _ => throw FormatException('unknown room type $s'),
      };

  /// Short label shown on the room banner.
  String get label => switch (this) {
        code => 'CODE',
        architecture => 'ARCHITECTURE',
        aiReview => 'AI REVIEW',
        blueprint => 'BLUEPRINT',
        story => 'STORY',
        breakIt => 'BREAK IT',
        bigO => 'BIG-O',
        predictOutput => 'PREDICT OUTPUT',
        spotBug => 'SPOT THE BUG',
        sql => 'SQL',
        concurrency => 'CONCURRENCY',
        langTrivia => 'LANGUAGE',
        api => 'APIS & NETWORKING',
        gitLinux => 'GIT & LINUX',
        security => 'SECURITY',
        boss => 'BOSS',
      };

  /// Quick rooms are short breathers between heavy rooms.
  bool get isQuick => const {
        bigO, predictOutput, spotBug, sql, concurrency, langTrivia, api, gitLinux, security,
      }.contains(this);

  /// Credits for clearing the room (plan section 7). Code rooms use difficulty.
  int baseCredits(int difficulty) => switch (this) {
        code => const [30, 45, 60][(difficulty - 1).clamp(0, 2)],
        architecture || blueprint => 20,
        story || breakIt || aiReview => 15,
        boss => 0,
        _ => 10,
      };
}

class CodeTest {
  const CodeTest(this.input, this.expected, {this.hidden = false});
  final String input;
  final String expected;
  final bool hidden;
}

/// One language's files for a code room. The player only sees [starter];
/// [driver] is appended to their code to read the test input and print.
class CodeLang {
  const CodeLang({
    required this.starter,
    required this.solution,
    required this.driver,
    this.halfCode,
    this.prelude = '',
  });
  final String starter, solution, driver, prelude;
  final String? halfCode;
}

class Pick {
  const Pick(this.choices, this.answers);
  final List<String> choices;
  final Set<int> answers;
}

class AiSolution {
  const AiSolution(this.label, this.code);
  final String label, code;
}

class Room {
  const Room({
    required this.id,
    required this.type,
    required this.skill,
    required this.difficulty,
    required this.prompt,
    this.title,
    this.brief,
    this.language,
    this.code,
    this.choices = const [],
    this.answers = const {},
    this.explanation = '',
    this.hint,
    this.pseudocode,
    this.solutions = const [],
    this.langs = const {},
    this.tests = const [],
    this.clarify,
    this.clarifyWhy,
    this.complexity,
    this.stages = const [],
  });

  final String id;
  final RoomType type;
  final String skill;
  final int difficulty;
  final String prompt;
  final String? title;

  /// Code rooms: vague version shown until Clarify is answered.
  final String? brief;

  /// For snippets: which language the code is in (null = any language).
  final String? language;
  final String? code;
  final List<String> choices;
  final Set<int> answers;
  final String explanation;
  final String? hint;
  final String? pseudocode;
  final List<AiSolution> solutions;

  // Code rooms
  final Map<String, CodeLang> langs;
  final List<CodeTest> tests;
  final Pick? clarify;

  /// Why the right clarify questions matter (shown after ASK).
  final String? clarifyWhy;
  final Pick? complexity;

  // Bosses
  final List<Room> stages;

  bool get multi => answers.length > 1;
  bool isCorrect(Set<int> picked) =>
      picked.length == answers.length && picked.containsAll(answers);

  /// Usable in a run in [lang]?
  bool fits(String lang) => switch (type) {
        RoomType.code => langs.containsKey(lang),
        RoomType.boss => stages.every((s) => s.fits(lang)),
        _ => language == null || language == lang,
      };

  bool get hasCode => type == RoomType.code || stages.any((s) => s.type == RoomType.code);

  static Set<int> _set(dynamic a) =>
      a is List ? {for (final x in a) (x as num).toInt()} : {(a as num).toInt()};

  static Pick? _pick(dynamic j) => j is Map
      ? Pick([for (final c in j['choices'] as List) c.toString()], _set(j['answers'] ?? j['answer']))
      : null;

  static Room fromJson(Map<String, dynamic> j) {
    final type = RoomType.parse(j['type'] as String);
    final langs = <String, CodeLang>{};
    final rawLangs = j['languages'];
    if (rawLangs is Map) {
      rawLangs.forEach((k, v) {
        final m = v as Map;
        langs[k.toString()] = CodeLang(
          starter: m['starter'].toString(),
          solution: m['solution'].toString(),
          driver: m['driver'].toString(),
          halfCode: m['halfCode']?.toString(),
          prelude: (m['prelude'] ?? '').toString(),
        );
      });
    }
    final room = Room(
      id: j['id'].toString(),
      type: type,
      title: j['title']?.toString(),
      brief: j['brief']?.toString(),
      skill: (j['skill'] ?? type.label).toString(),
      difficulty: (j['difficulty'] as num? ?? 1).toInt(),
      prompt: (j['prompt'] ?? '').toString(),
      language: j['language']?.toString(),
      code: j['code']?.toString(),
      choices: [for (final c in (j['choices'] as List? ?? const [])) c.toString()],
      answers: j['answer'] == null && j['answers'] == null ? const {} : _set(j['answers'] ?? j['answer']),
      explanation: (j['explanation'] ?? '').toString(),
      hint: j['hint']?.toString(),
      pseudocode: j['pseudocode']?.toString(),
      solutions: [
        for (final s in (j['solutions'] as List? ?? const []))
          AiSolution((s as Map)['label'].toString(), s['code'].toString()),
      ],
      langs: langs,
      tests: [
        for (final t in (j['tests'] as List? ?? const []))
          CodeTest((t as Map)['input'].toString(), t['expected'].toString(), hidden: t['hidden'] == true),
      ],
      clarify: _pick(j['clarify']),
      clarifyWhy: j['clarifyWhy']?.toString(),
      complexity: _pick(j['complexity']),
      stages: [
        for (final (i, s) in (j['stages'] as List? ?? const []).indexed)
          Room.fromJson({
            ...Map<String, dynamic>.from(s as Map),
            if ((s['id'] ?? '').toString().isEmpty) 'id': '${j['id']}-s${i + 1}',
          }),
      ],
    );
    // Choice rooms need valid answers; spot_bug answers are 1-based lines.
    if (type != RoomType.code && type != RoomType.boss) {
      final limit = type == RoomType.spotBug ? (room.code ?? '').split('\n').length + 1 : room.choices.length;
      final low = type == RoomType.spotBug ? 1 : 0;
      if (room.answers.isEmpty || room.answers.any((a) => a < low || a >= limit)) {
        throw FormatException('bad answer in ${room.id}');
      }
    }
    return room;
  }
}

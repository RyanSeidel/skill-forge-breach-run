import 'dart:math';

import 'package:flutter/services.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:material_ui/material_ui.dart';

import '../../breach/code_runner.dart';
import '../../breach/room.dart';
import '../../breach/run_state.dart';
import '../../services/audio_service.dart';
import '../../themes/game_theme.dart';
import '../../widgets/code_block.dart';
import '../../widgets/game_button.dart';
import '../../widgets/quiz_ui.dart';
import 'choice_room.dart';

enum CodeStep { clarify, code, complexity }

/// Clarify → type real code and run the tests → state the complexity.
class CodeRoomView extends StatefulWidget {
  const CodeRoomView({
    super.key,
    required this.room,
    required this.run,
    required this.onDone,
    this.demoStep,
    this.demoCode,
    this.demoReport,
  });

  final Room room;
  final RunState run;
  final ValueChanged<RoomCompletion> onDone;

  // Screenshot mode only.
  final CodeStep? demoStep;
  final String? demoCode;
  final RunReport? demoReport;

  @override
  State<CodeRoomView> createState() => _CodeRoomViewState();
}

class _CodeRoomViewState extends State<CodeRoomView> {
  late CodeStep _step = widget.demoStep ?? (widget.room.clarify != null ? CodeStep.clarify : CodeStep.code);
  late final CodeLang _lang = widget.room.langs[widget.run.config.language]!;
  late final TextEditingController _editor = TextEditingController(text: widget.demoCode ?? _lang.starter);
  final _editorFocus = FocusNode();

  // Clarify
  final Set<int> _clarifyPicked = {};
  // The data always lists the right questions first, so show them in a random order.
  late final List<int> _clarifyOrder = [for (var i = 0; i < (widget.room.clarify?.choices.length ?? 0); i++) i]..shuffle(Random());
  bool _clarifyChecked = false;
  int _clarifyBonus = 0;

  // Code
  late int _submitsLeft = widget.run.config.difficulty.submits;
  int _submitsUsed = 0;
  bool _running = false;
  String _runningLabel = '';
  late RunReport? _report = widget.demoReport;
  bool _reportWasSubmit = false;
  int _revealed = 0;
  bool _hint = false, _pseudo = false;

  // Complexity
  int? _complexityPick;

  Room get r => widget.room;
  List<CodeTest> get _visible => [for (final t in r.tests) if (!t.hidden) t];
  List<CodeTest> get _hidden => [for (final t in r.tests) if (t.hidden) t];

  @override
  void dispose() {
    _editor.dispose();
    _editorFocus.dispose();
    super.dispose();
  }

  // ---- clarify
  void _checkClarify() {
    final c = r.clarify!;
    if (_clarifyPicked.length != c.answers.length) return;
    final ok = _clarifyPicked.containsAll(c.answers);
    AudioService.instance.playSfx(ok ? Sfx.start : Sfx.back);
    setState(() {
      _clarifyChecked = true;
      _clarifyBonus = ok ? 10 : 0;
    });
  }

  // ---- code
  Future<void> _runTests({required bool submit}) async {
    if (_running) return;
    if (submit && _submitsLeft <= 0) return;
    AudioService.instance.playSfx(Sfx.click);
    setState(() {
      _running = true;
      _runningLabel = widget.run.config.language == 'cpp' ? 'Compiling and running…' : 'Running tests…';
    });
    final report = await CodeRunner.run(
      language: widget.run.config.language,
      userCode: _editor.text,
      lang: _lang,
      tests: submit ? r.tests : _visible,
    );
    if (!mounted) return;
    setState(() {
      _running = false;
      _report = report;
      _reportWasSubmit = submit;
      if (submit) {
        _submitsLeft--;
        _submitsUsed++;
      }
    });
    if (!submit) return;
    if (report.allPassed) {
      AudioService.instance.playSfx(Sfx.start);
      setState(() => _step = r.complexity != null ? CodeStep.complexity : _step);
      if (r.complexity == null) _finish(true);
    } else if (_submitsLeft <= 0) {
      AudioService.instance.playSfx(Sfx.back);
    }
  }

  void _finish(bool correct, {int complexityBonus = 0}) {
    widget.onDone(RoomCompletion(
      correct: correct,
      clarifyBonus: _clarifyBonus,
      complexityBonus: complexityBonus,
      firstTry: correct && _submitsUsed == 1,
    ));
  }

  void _use(Item i) {
    if (!widget.run.use(i)) return;
    if (i == Item.skip) {
      widget.onDone(const RoomCompletion(correct: false, skipped: true));
      return;
    }
    setState(() {
      switch (i) {
        case Item.nudge:
          _hint = true;
        case Item.pseudocode:
          _pseudo = true;
        case Item.halfCode:
          _editor.text = _lang.halfCode ?? _editor.text;
        case Item.revealTest:
          _revealed++;
        case Item.extraSubmit:
          _submitsLeft++;
        default:
          break;
      }
    });
  }

  /// Tab inserts four spaces instead of moving focus.
  KeyEventResult _editorKey(FocusNode node, KeyEvent e) {
    if (e is! KeyDownEvent && e is! KeyRepeatEvent) return KeyEventResult.ignored;
    if (e.logicalKey != LogicalKeyboardKey.tab) return KeyEventResult.ignored;
    final sel = _editor.selection;
    final text = _editor.text;
    final start = sel.isValid ? sel.start : text.length;
    final end = sel.isValid ? sel.end : text.length;
    _editor.value = TextEditingValue(
      text: text.replaceRange(start, end, '    '),
      selection: TextSelection.collapsed(offset: start + 4),
    );
    return KeyEventResult.handled;
  }

  @override
  Widget build(BuildContext context) {
    return switch (_step) {
      CodeStep.clarify => _buildClarify(context),
      CodeStep.code => _buildCode(context),
      CodeStep.complexity => _buildComplexity(context),
    };
  }

  Widget _stepper(GameTheme t) {
    Widget dot(String label, CodeStep s) {
      final active = _step == s, done = _step.index > s.index;
      final c = active ? t.primary : (done ? t.good : t.textDim);
      return Row(mainAxisSize: MainAxisSize.min, children: [
        Icon(done ? Icons.check_circle_rounded : (active ? Icons.radio_button_checked_rounded : Icons.radio_button_unchecked_rounded), size: 18, color: c),
        const SizedBox(width: 6),
        Text(label, style: t.mono(size: 14, color: c)),
      ]);
    }

    return Wrap(spacing: 18, runSpacing: 6, children: [
      if (r.clarify != null) dot('1 CLARIFY', CodeStep.clarify),
      dot('${r.clarify != null ? 2 : 1} CODE', CodeStep.code),
      if (r.complexity != null) dot('${r.clarify != null ? 3 : 2} COMPLEXITY', CodeStep.complexity),
    ]);
  }

  /// While Clarify is unanswered only the vague brief shows; the full rules
  /// are the reward for asking.
  bool get _hidingRules => _step == CodeStep.clarify && !_clarifyChecked && r.brief != null;

  Widget _problem(GameTheme t) {
    final revealed = _step == CodeStep.clarify && _clarifyChecked && r.brief != null;
    return Panel(
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        RoomBanner(room: r, title: r.title),
        const SizedBox(height: 10),
        _stepper(t),
        const SizedBox(height: 14),
        if (_hidingRules) ...[
          Text(r.brief!, style: t.body(size: 19, height: 1.45)),
          const SizedBox(height: 8),
          Text('The interviewer left out the details. Ask to find them.',
              style: t.body(size: 15, color: t.textDim)),
        ] else ...[
          if (revealed)
            Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text('THE INTERVIEWER ANSWERS', style: t.mono(size: 13, color: t.good)),
              const SizedBox(height: 6),
              Text(r.prompt, style: t.body(size: 19, height: 1.45)),
            ]).animate().fadeIn(duration: 450.ms).slideY(begin: 0.15, curve: Curves.easeOut)
          else
            Text(r.prompt, style: t.body(size: 19, height: 1.45)),
        ],
      ]),
    );
  }

  Widget _buildClarify(BuildContext context) {
    final t = context.gt;
    final c = r.clarify!;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      _problem(t),
      const SizedBox(height: 16),
      Text('Before you code, ask the interviewer. Pick the ${c.answers.length} questions worth asking.',
          style: t.body(size: 18, weight: FontWeight.w700, color: t.warn)),
      const SizedBox(height: 12),
      for (final (pos, i) in _clarifyOrder.indexed) ...[
        ChoiceTile(
          index: pos,
          text: c.choices[i],
          state: !_clarifyChecked
              ? (_clarifyPicked.contains(i) ? ChoiceState.selected : ChoiceState.normal)
              : c.answers.contains(i)
                  ? ChoiceState.correct
                  : (_clarifyPicked.contains(i) ? ChoiceState.missed : ChoiceState.dim),
          onTap: _clarifyChecked
              ? null
              : () => setState(() {
                    if (!_clarifyPicked.remove(i) && _clarifyPicked.length < c.answers.length) _clarifyPicked.add(i);
                  }),
        ),
        const SizedBox(height: 10),
      ],
      if (_clarifyChecked)
        InfoNote(
          icon: _clarifyBonus > 0 ? Icons.check_circle_outline_rounded : Icons.info_outline_rounded,
          color: _clarifyBonus > 0 ? t.good : t.warn,
          title: _clarifyBonus > 0 ? 'Great questions. Clarify bonus +10' : 'Not quite. The green ones change how you solve it.',
          body: r.clarifyWhy ?? 'Good clarifying questions pin down edge cases and the rules before you write any code.',
        ),
      const SizedBox(height: 18),
      Center(
        child: GameButton(
          label: _clarifyChecked ? 'START CODING' : 'ASK',
          icon: _clarifyChecked ? Icons.code_rounded : Icons.help_outline_rounded,
          width: 280,
          selected: _clarifyPicked.length == c.answers.length,
          onPressed: _clarifyChecked ? () => setState(() => _step = CodeStep.code) : _checkClarify,
        ),
      ),
    ]);
  }

  Widget _buildCode(BuildContext context) {
    final t = context.gt;
    final usable = {
      if (r.hint != null && !_hint) Item.nudge,
      if (r.pseudocode != null && !_pseudo) Item.pseudocode,
      if (_lang.halfCode != null) Item.halfCode,
      if (_revealed < _hidden.length) Item.revealTest,
      Item.extraSubmit,
      Item.skip,
    };
    final out = _submitsLeft <= 0 && !(_report?.allPassed ?? false);

    final left = Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      _problem(t),
      const SizedBox(height: 14),
      Panel(
        padding: const EdgeInsets.all(18),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          const SectionLabel('Examples'),
          for (final x in _visible) _example(t, x),
          for (final x in _hidden.take(_revealed)) _example(t, x, revealed: true),
          if (_hidden.length > _revealed)
            Text('+ ${_hidden.length - _revealed} hidden tests run on submit', style: t.mono(size: 14, color: t.textDim)),
        ]),
      ),
      if (_hint) InfoNote(icon: Icons.lightbulb_outline_rounded, title: 'Nudge', body: r.hint!),
      if (_pseudo) InfoNote(icon: Icons.notes_rounded, title: 'Pseudocode', body: r.pseudocode!, mono: true),
      ItemBar(run: widget.run, usable: usable, onUse: _use),
    ]);

    final right = Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Container(
        decoration: BoxDecoration(
          color: const Color(0xF2070A10),
          border: Border.all(color: t.primary.withValues(alpha: 0.5), width: 1.5),
        ),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
            color: t.primary.withValues(alpha: 0.12),
            child: Row(children: [
              Icon(Icons.edit_note_rounded, size: 18, color: t.primary),
              const SizedBox(width: 8),
              Text('main.${widget.run.config.language == 'cpp' ? 'cpp' : 'py'}  ·  ${CodeBlock.languageLabel(widget.run.config.language)}',
                  style: t.mono(size: 13, color: t.textDim)),
              const Spacer(),
              Text('TAB = 4 SPACES', style: t.mono(size: 12, color: t.textDim)),
            ]),
          ),
          Focus(
            onKeyEvent: _editorKey,
            child: TextField(
              controller: _editor,
              focusNode: _editorFocus,
              maxLines: null,
              minLines: 16,
              keyboardType: TextInputType.multiline,
              style: CodeBlock.style(15, const Color(0xFFDCE3EE)),
              cursorColor: t.primary,
              decoration: const InputDecoration(
                border: InputBorder.none,
                contentPadding: EdgeInsets.all(14),
                isCollapsed: false,
              ),
            ),
          ),
        ]),
      ),
      const SizedBox(height: 14),
      Wrap(alignment: WrapAlignment.center, spacing: 12, runSpacing: 10, children: [
        GameButton(
          label: 'RUN TESTS',
          icon: Icons.play_arrow_rounded,
          width: 230,
          onPressed: () => _runTests(submit: false),
        ),
        GameButton(
          label: 'SUBMIT ($_submitsLeft LEFT)',
          icon: Icons.upload_rounded,
          width: 290,
          selected: !out,
          color: t.secondary,
          onPressed: () => _runTests(submit: true),
        ),
      ]),
      const SizedBox(height: 14),
      if (_running)
        Row(mainAxisAlignment: MainAxisAlignment.center, children: [
          SizedBox(width: 18, height: 18, child: CircularProgressIndicator(strokeWidth: 2, color: t.primary)),
          const SizedBox(width: 10),
          Text(_runningLabel, style: t.mono(size: 15, color: t.primary)),
        ])
      else if (_report != null)
        _reportView(t, _report!),
      if (out) ...[
        const SizedBox(height: 14),
        InfoNote(icon: Icons.error_outline_rounded, color: t.miss, title: 'Out of submits', body: 'This room is lost. Take the hit and keep going.'),
        const SizedBox(height: 12),
        Center(
          child: GameButton(
            label: 'CONTINUE',
            icon: Icons.arrow_forward_rounded,
            width: 240,
            selected: true,
            onPressed: () => _finish(false),
          ),
        ),
      ],
    ]);

    return LayoutBuilder(builder: (context, c) {
      if (c.maxWidth < 1000) {
        return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [left, const SizedBox(height: 16), right]);
      }
      return Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Expanded(flex: 5, child: left),
        const SizedBox(width: 18),
        Expanded(flex: 6, child: right),
      ]);
    });
  }

  Widget _example(GameTheme t, CodeTest x, {bool revealed = false}) {
    String show(String s) => s.isEmpty ? '(empty)' : s.replaceAll('\n', '  ⏎  ');
    return Container(
      margin: const EdgeInsets.only(bottom: 8),
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(
        color: Colors.black.withValues(alpha: 0.3),
        border: Border(left: BorderSide(color: revealed ? t.warn : t.primary, width: 3)),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        if (revealed) Text('REVEALED HIDDEN TEST', style: t.mono(size: 12, color: t.warn)),
        Text('in:  ${show(x.input)}', style: CodeBlock.style(14, t.text)),
        Text('out: ${show(x.expected)}', style: CodeBlock.style(14, t.good)),
      ]),
    );
  }

  Widget _reportView(GameTheme t, RunReport rep) {
    if (rep.compileError != null) {
      return InfoNote(icon: Icons.build_circle_outlined, color: t.miss, title: "It didn't build", body: rep.compileError!, mono: true);
    }
    return Panel(
      padding: const EdgeInsets.all(16),
      color: rep.allPassed ? t.good : t.miss,
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Text(
            rep.allPassed
                ? (_reportWasSubmit ? 'ALL TESTS PASSED' : 'EXAMPLES PASS. NOW SUBMIT.')
                : '${rep.passed} / ${rep.outcomes.length} TESTS PASSED',
            style: t.mono(size: 17, color: rep.allPassed ? t.good : t.miss),
          ),
        ]),
        const SizedBox(height: 10),
        Wrap(spacing: 6, runSpacing: 6, children: [
          for (final (i, o) in rep.outcomes.indexed)
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
              color: (o.passed ? t.good : t.miss).withValues(alpha: 0.2),
              child: Row(mainAxisSize: MainAxisSize.min, children: [
                Icon(o.passed ? Icons.check_rounded : Icons.close_rounded, size: 14, color: o.passed ? t.good : t.miss),
                const SizedBox(width: 4),
                Text(o.test.hidden ? 'hidden ${i + 1}' : 'test ${i + 1}', style: t.mono(size: 13, color: o.passed ? t.good : t.miss)),
              ]),
            ).animate().fadeIn(delay: (80 * i).ms).scale(begin: const Offset(0.8, 0.8)),
        ]),
        for (final o in rep.outcomes.where((o) => !o.passed).take(1)) ...[
          const SizedBox(height: 10),
          if (o.test.hidden && _revealed == 0)
            Text('A hidden test failed. Think about edge cases, or buy "Reveal a test".', style: t.body(size: 15, color: t.textDim))
          else
            Text(
              'in:       ${o.test.input.isEmpty ? '(empty)' : o.test.input.replaceAll('\n', ' ⏎ ')}\n'
              'expected: ${o.test.expected}\n'
              'got:      ${o.actual.trim().isEmpty ? '(nothing)' : o.actual.trim()}'
              '${o.error != null ? '\n\n${o.error}' : ''}',
              style: CodeBlock.style(13, t.text),
            ),
        ],
      ]),
    );
  }

  Widget _buildComplexity(BuildContext context) {
    final t = context.gt;
    final c = r.complexity!;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      _problem(t),
      const SizedBox(height: 16),
      InfoNote(icon: Icons.check_circle_outline_rounded, color: t.good, title: 'All tests passed!', body: 'Last step: the interviewer asks about complexity.'),
      const SizedBox(height: 14),
      Text("What's the time complexity of the best solution?", style: t.body(size: 19, weight: FontWeight.w700)),
      const SizedBox(height: 12),
      for (final (i, text) in c.choices.indexed) ...[
        ChoiceTile(
          index: i,
          text: text,
          state: _complexityPick == null
              ? ChoiceState.normal
              : c.answers.contains(i)
                  ? ChoiceState.correct
                  : (_complexityPick == i ? ChoiceState.missed : ChoiceState.dim),
          onTap: _complexityPick != null ? null : () => setState(() => _complexityPick = i),
        ),
        const SizedBox(height: 10),
      ],
      if (_complexityPick != null) ...[
        InfoNote(
          icon: Icons.speed_rounded,
          color: c.answers.contains(_complexityPick) ? t.good : t.warn,
          title: c.answers.contains(_complexityPick) ? 'Correct. Complexity bonus +10' : 'Not quite, but the room is still cleared.',
          body: r.explanation,
        ),
        const SizedBox(height: 16),
        Center(
          child: GameButton(
            label: 'CLAIM ROOM',
            icon: Icons.emoji_events_rounded,
            width: 260,
            selected: true,
            onPressed: () => _finish(true, complexityBonus: c.answers.contains(_complexityPick) ? 10 : 0),
          ),
        ),
      ],
    ]);
  }
}

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../../breach/breach_store.dart';
import '../../breach/code_runner.dart';
import '../../breach/flavor.dart';
import '../../breach/room.dart';
import '../../breach/room_bank.dart';
import '../../breach/run_state.dart';
import 'package:forge_ui/forge_ui.dart';
import 'run_screen.dart';

/// Breach Run home: stats, language, difficulty, start.
class BreachHomeScreen extends StatefulWidget {
  const BreachHomeScreen({super.key, this.demoLanguages});

  /// Screenshot mode: pretend these languages can run.
  final Set<String>? demoLanguages;

  @override
  State<BreachHomeScreen> createState() => _BreachHomeScreenState();
}

class _BreachHomeScreenState extends State<BreachHomeScreen> {
  static const _languages = [('python', 'Python'), ('cpp', 'C++'), ('java', 'Java')];
  String _lang = 'python';
  Difficulty _diff = Difficulty.normal;
  Set<String>? _runnable;

  @override
  void initState() {
    super.initState();
    _runnable = widget.demoLanguages;
    if (_runnable == null) {
      CodeRunner.available().then((v) {
        if (mounted) setState(() => _runnable = v);
      });
    }
    SharedPreferences.getInstance().then((p) {
      if (!mounted) return;
      setState(() {
        _lang = p.getString('breach.lang') ?? _lang;
        _diff = Difficulty.values.asNameMap()[p.getString('breach.diff')] ?? _diff;
      });
    }).catchError((_) {});
  }

  bool _hasContent(String lang) => RoomBank.instance.all.any((r) => r.type == RoomType.code && r.fits(lang));

  // This is the game's first screen, so there's nothing to go back to.
  Future<void> _settings() async {
    await showSettingsDialog(context);
    if (mounted) setState(() {}); // a new theme changes the run's flavor text
  }

  Future<void> _start() async {
    if (!_hasContent(_lang)) return;
    SharedPreferences.getInstance().then((p) {
      p.setString('breach.lang', _lang);
      p.setString('breach.diff', _diff.name);
    }).catchError((_) {});
    final config = RunConfig(language: _lang, difficulty: _diff, codeLanguages: _runnable ?? const {});
    final run = RunState.generate(config, RoomBank.instance.all);
    AudioService.instance.playSfx(Sfx.start);
    await Navigator.of(context).push(GlitchRoute<void>(RunScreen(run: run)));
    if (mounted) setState(() {});
  }

  void _howTo() {
    showGameDialog<bool>(
      context,
      title: 'HOW BREACH RUN WORKS',
      message: '3 floors of rooms, then a boss.\n\n'
          'Clear a room to earn currency. Miss one and you lose a life.\n\n'
          'After every room, visit the Merchant: hints, test reveals, half the code, extra lives, or skips.\n\n'
          'Code rooms: clarify the problem, type real code, run the tests, then name the complexity.\n\n'
          'Lose every life and the run ends. Everything you missed is shown at the end.',
      actions: [('GOT IT', true, Icons.check_rounded)],
    );
  }

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final flavor = RunFlavor.of(t);
    final store = BreachStore.instance;
    final runnable = _runnable;
    final canCode = runnable?.contains(_lang) ?? false;

    return GameScreen(
      onBack: () {},
      hint: 'ENTER  START RUN',
      onKey: (e) {
        if (e is KeyDownEvent && (e.logicalKey == LogicalKeyboardKey.enter || e.logicalKey == LogicalKeyboardKey.numpadEnter)) {
          _start();
          return KeyEventResult.handled;
        }
        return KeyEventResult.ignored;
      },
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Center(child: GlitchText('BREACH RUN', style: t.display(size: 56, spacing: 6))),
        const SizedBox(height: 6),
        Text('INTERVIEW PREP  ·  ${flavor.story.toUpperCase()}',
            textAlign: TextAlign.center, style: t.mono(size: 14, color: t.subtitleColor).copyWith(letterSpacing: 2)),
        const SizedBox(height: 20),
        ListenableBuilder(
          listenable: store,
          builder: (context, _) => Wrap(alignment: WrapAlignment.center, spacing: 12, runSpacing: 12, children: [
            _stat(t, 'Level', '${store.level}', t.secondary),
            _stat(t, 'Total XP', '${store.totalXp}', t.warn),
            _stat(t, 'Runs', '${store.runs.length}', t.primary),
            _stat(t, 'Bosses beaten', '${store.wins}', t.good),
          ]),
        ).animate().fadeIn(duration: 300.ms),
        const SizedBox(height: 20),
        Panel(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            const SectionLabel('Language'),
            Wrap(spacing: 12, runSpacing: 10, children: [
              for (final (id, name) in _languages)
                OptionChip(
                  label: _hasContent(id) ? name : '$name (coming soon)',
                  selected: _lang == id,
                  enabled: _hasContent(id),
                  onTap: () => setState(() => _lang = id),
                ),
            ]),
            const SizedBox(height: 10),
            if (runnable == null)
              Text('Checking for compilers…', style: t.body(size: 15, color: t.textDim))
            else if (canCode)
              Row(children: [
                Icon(Icons.check_circle_rounded, size: 18, color: t.good),
                const SizedBox(width: 8),
                Text('Code rooms ready: your code runs on this computer.', style: t.body(size: 15, color: t.good)),
              ])
            else
              Row(children: [
                Icon(Icons.info_outline_rounded, size: 18, color: t.warn),
                const SizedBox(width: 8),
                Expanded(
                  child: Text(
                    runnable.isEmpty
                        ? 'Code rooms need the Windows app. This run uses every other room type.'
                        : 'No ${_languages.firstWhere((l) => l.$1 == _lang).$2} compiler found. This run skips code rooms.',
                    style: t.body(size: 15, color: t.warn),
                  ),
                ),
              ]),
            const SizedBox(height: 22),
            const SectionLabel('Difficulty'),
            for (final d in Difficulty.values) ...[
              _DifficultyRow(d: d, selected: _diff == d, onTap: () => setState(() => _diff = d), flavor: flavor),
              const SizedBox(height: 8),
            ],
          ]),
        ).animate().fadeIn(delay: 150.ms).slideY(begin: 0.05),
        const SizedBox(height: 22),
        ButtonRow(children: [
          GameButton(label: 'SETTINGS', icon: Icons.tune_rounded, width: 220, onPressed: _settings),
          GameButton(label: 'HOW IT WORKS', icon: Icons.help_outline_rounded, width: 270, onPressed: _howTo),
          GameButton(label: 'START RUN', icon: Icons.bolt_rounded, width: 280, selected: true, sound: Sfx.start, onPressed: _start),
        ]),
        if (!kIsWeb) ...[
          const SizedBox(height: 14),
          Center(
            child: GameButton(
                label: 'QUIT', icon: Icons.power_settings_new_rounded, width: 200, color: t.secondary, onPressed: quitGame),
          ),
        ],
      ]),
    );
  }

  Widget _stat(GameTheme t, String label, String value, Color c) => Panel(
        color: c,
        width: 170,
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 12),
        child: Column(children: [
          Text(value, style: t.display(size: 28, color: c, shadows: t.glow(c, strength: 0.5))),
          const SizedBox(height: 2),
          Text(label.toUpperCase(), style: t.mono(size: 13, color: t.textDim)),
        ]),
      );
}

class _DifficultyRow extends StatelessWidget {
  const _DifficultyRow({required this.d, required this.selected, required this.onTap, required this.flavor});
  final Difficulty d;
  final bool selected;
  final VoidCallback onTap;
  final RunFlavor flavor;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final c = switch (d) {
      Difficulty.easy => t.good,
      Difficulty.normal => t.warn,
      Difficulty.hard => t.miss,
    };
    return MouseRegion(
      cursor: SystemMouseCursors.click,
      child: GestureDetector(
        onTap: () {
          AudioService.instance.playSfx(Sfx.blip);
          onTap();
        },
        child: AnimatedContainer(
          duration: const Duration(milliseconds: 160),
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
          decoration: BoxDecoration(
            color: selected ? c.withValues(alpha: 0.16) : Colors.black.withValues(alpha: 0.2),
            border: Border.all(color: selected ? c : t.textDim.withValues(alpha: 0.3), width: selected ? 2 : 1),
          ),
          child: Row(children: [
            Icon(selected ? Icons.radio_button_checked_rounded : Icons.radio_button_unchecked_rounded, color: selected ? c : t.textDim),
            const SizedBox(width: 12),
            SizedBox(width: 110, child: Text(d.label, style: t.display(size: 17, spacing: 2, color: c))),
            Expanded(child: Text(d.blurb, style: t.body(size: 16))),
            Row(mainAxisSize: MainAxisSize.min, children: [
              for (var i = 0; i < d.lives; i++) Icon(flavor.lifeIcon, size: 16, color: t.miss),
            ]),
            const SizedBox(width: 12),
            Text('${(d.codeShare * 100).round()}% code', style: t.mono(size: 14, color: t.textDim)),
          ]),
        ),
      ),
    );
  }
}

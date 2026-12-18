import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../../breach/breach_store.dart';
import '../../breach/code_runner.dart';
import '../../breach/flavor.dart';
import '../../breach/problem_filter.dart';
import '../../breach/room.dart';
import '../../breach/room_bank.dart';
import '../../breach/run_state.dart';
import 'package:forge_ui/forge_ui.dart';
import 'run_screen.dart';

/// Breach Run home: stats, language, difficulty, problem kinds, start.
class BreachHomeScreen extends StatefulWidget {
  const BreachHomeScreen({super.key, this.demoLanguages, this.demoPicks});

  /// Screenshot mode: pretend these languages can run.
  final Set<String>? demoLanguages;

  /// Screenshot mode: start with these problem kinds picked.
  final Set<String>? demoPicks;

  @override
  State<BreachHomeScreen> createState() => _BreachHomeScreenState();
}

class _BreachHomeScreenState extends State<BreachHomeScreen> {
  static const _languages = [('python', 'Python'), ('cpp', 'C++'), ('java', 'Java')];
  String _lang = 'python';
  Difficulty _diff = Difficulty.normal;
  Set<String>? _runnable;

  /// Picked problem kinds; null is Random (every kind).
  Set<String>? _picked;

  @override
  void initState() {
    super.initState();
    _runnable = widget.demoLanguages;
    _picked = widget.demoPicks;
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
        _picked = decodePicks(p.getStringList('breach.problems')) ?? _picked;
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
      final picks = encodePicks(_picked);
      picks == null ? p.remove('breach.problems') : p.setStringList('breach.problems', picks);
    }).catchError((_) {});
    final config = _config;
    final run = RunState.generate(config, RoomBank.instance.all);
    if (run.filled.isNotEmpty) {
      final plan = RunState.plan(config, RoomBank.instance.all);
      await showGameDialog<bool>(
        context,
        title: 'RELATED PROBLEMS ADDED',
        message: 'Only ${plan.matched} ${plan.matched == 1 ? 'room matches' : 'rooms match'} your picks, '
            'so this run also uses related problems:\n\n${run.filled.map((k) => k.label).join(', ')}',
        actions: [('START', true, Icons.bolt_rounded)],
      );
      if (!mounted) return;
    }
    AudioService.instance.playSfx(Sfx.start);
    await Navigator.of(context).push(GlitchRoute<void>(RunScreen(run: run)));
    if (mounted) setState(() {});
  }

  RunConfig get _config =>
      RunConfig(language: _lang, difficulty: _diff, codeLanguages: _runnable ?? const {}, problems: _picked);

  /// Tapping a kind: from Random it picks only that kind (a drill); else it
  /// toggles it, and un-picking the last one goes back to Random.
  void _toggle(String id) => setState(() {
        final p = _picked;
        if (p == null) {
          _picked = {id};
        } else if (!p.remove(id)) {
          p.add(id);
        } else if (p.isEmpty) {
          _picked = null;
        }
      });

  void _toggleGroup(List<ProblemKind> kinds) => setState(() {
        final ids = [for (final k in kinds) k.id];
        final p = _picked ?? <String>{};
        if (_picked != null && ids.every(p.contains)) {
          p.removeAll(ids);
        } else {
          p.addAll(ids);
        }
        _picked = p.isEmpty ? null : p;
      });

  Widget _problems(GameTheme t, bool canCode) {
    final plan = RunState.plan(_config, RoomBank.instance.all);
    final picked = _picked;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      const SectionLabel('Problems'),
      OptionChip(label: 'Random (all)', selected: picked == null, onTap: () => setState(() => _picked = null)),
      for (final g in ProblemGroup.values) ...[
        const SizedBox(height: 14),
        Builder(builder: (context) {
          final kinds = [for (final k in problemKinds) if (k.group == g) k];
          final off = g == ProblemGroup.coding && !canCode;
          return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(off ? '${g.label.toUpperCase()}  ·  NEEDS A COMPILER' : g.label.toUpperCase(),
                style: t.mono(size: 14, color: t.textDim)),
            const SizedBox(height: 8),
            Wrap(spacing: 10, runSpacing: 10, children: [
              OptionChip(
                label: 'All',
                selected: picked != null && kinds.every((k) => picked.contains(k.id)),
                enabled: !off,
                onTap: () => _toggleGroup(kinds),
              ),
              for (final k in kinds)
                OptionChip(
                  label: k.label,
                  selected: picked?.contains(k.id) ?? false,
                  enabled: !off,
                  onTap: () => _toggle(k.id),
                ),
            ]),
          ]);
        }),
      ],
      const SizedBox(height: 14),
      Row(children: [
        Icon(plan.added.isEmpty ? Icons.check_circle_rounded : Icons.info_outline_rounded,
            size: 18, color: plan.added.isEmpty ? t.good : t.warn),
        const SizedBox(width: 8),
        Expanded(
          child: Text(
            picked == null
                ? '${plan.total} rooms in the mix.'
                : plan.added.isEmpty
                    ? '${plan.matched} ${plan.matched == 1 ? 'room matches' : 'rooms match'}.'
                    : '${plan.matched} ${plan.matched == 1 ? 'room matches' : 'rooms match'}. '
                        'The run adds related problems: ${plan.added.map((k) => k.label).join(', ')}.',
            style: t.body(size: 15, color: plan.added.isEmpty ? t.good : t.warn),
          ),
        ),
      ]),
    ]);
  }

  void _howTo() {
    showGameDialog<bool>(
      context,
      title: 'HOW BREACH RUN WORKS',
      message: '3 floors of rooms, then a boss.\n\n'
          'Clear a room to earn currency. Miss one and you lose a life.\n\n'
          'After every room, visit the Merchant: hints, test reveals, half the code, extra lives, or skips.\n\n'
          'Code rooms: clarify the problem, type real code, run the tests, then name the complexity.\n\n'
          'Problems: play everything (Random), or pick the kinds you want to drill. '
          'If too few rooms match, related problems fill the run.\n\n'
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
            const SizedBox(height: 14),
            _problems(t, canCode),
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

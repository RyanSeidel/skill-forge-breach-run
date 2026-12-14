import 'package:flutter/services.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:material_ui/material_ui.dart';

import '../../breach/breach_store.dart';
import '../../breach/code_runner.dart';
import '../../breach/flavor.dart';
import '../../breach/room.dart';
import '../../breach/room_bank.dart';
import '../../breach/run_state.dart';
import '../../services/audio_service.dart';
import '../../themes/game_theme.dart';
import '../../widgets/code_block.dart';
import '../../widgets/game_button.dart';
import '../../widgets/quiz_ui.dart';
import '../../widgets/transitions.dart';
import 'choice_room.dart';
import 'code_room.dart';

enum RunPhase { intro, room, result, merchant, summary }

class RunScreen extends StatefulWidget {
  const RunScreen({
    super.key,
    required this.run,
    this.phase = RunPhase.intro,
    this.demoResult,
    this.demoCodeStep,
    this.demoCode,
    this.demoReport,
  });

  final RunState run;
  final RunPhase phase;

  // Screenshot mode only.
  final RoomResult? demoResult;
  final CodeStep? demoCodeStep;
  final String? demoCode;
  final RunReport? demoReport;

  @override
  State<RunScreen> createState() => _RunScreenState();
}

class _RunScreenState extends State<RunScreen> {
  final _screen = GlobalKey<GameScreenState>();
  final _choice = GlobalKey<ChoiceRoomViewState>();
  late RunPhase _phase = widget.phase;
  late RoomResult? _last = widget.demoResult;
  int _roomKey = 0;
  bool _recorded = false;

  RunState get run => widget.run;

  void _refocus() => _screen.currentState?.focus.requestFocus();

  void _done(RoomCompletion c) {
    final result = run.resolve(
      correct: c.correct,
      skipped: c.skipped,
      picked: c.picked,
      clarifyBonus: c.clarifyBonus,
      complexityBonus: c.complexityBonus,
      firstTry: c.firstTry,
    );
    AudioService.instance.playSfx(switch (result.outcome) {
      Outcome.cleared => Sfx.start,
      Outcome.missed => Sfx.back,
      Outcome.skipped => Sfx.click,
    });
    setState(() {
      _last = result;
      _phase = RunPhase.result;
    });
    _refocus();
  }

  void _continue() {
    AudioService.instance.playSfx(Sfx.click);
    setState(() {
      switch (_phase) {
        case RunPhase.intro:
          _phase = RunPhase.room;
          _roomKey++;
        case RunPhase.result:
          if (run.lives <= 0) {
            _phase = RunPhase.summary;
          } else if (run.inBoss) {
            run.advance();
            if (run.won) {
              _phase = RunPhase.summary;
            } else {
              _phase = RunPhase.room;
              _roomKey++;
            }
          } else {
            run.restock();
            _phase = RunPhase.merchant;
          }
        case RunPhase.merchant:
          final newFloor = run.advance();
          _phase = newFloor ? RunPhase.intro : RunPhase.room;
          _roomKey++;
        default:
          break;
      }
    });
    if (_phase == RunPhase.summary) _record();
    _refocus();
  }

  Future<void> _record() async {
    if (_recorded) return;
    _recorded = true;
    await BreachStore.instance.record(run);
  }

  Future<void> _quit() async {
    if (_phase == RunPhase.summary) {
      Navigator.of(context).pop();
      return;
    }
    final leave = await showGameDialog<bool>(
      context,
      title: 'ABANDON RUN?',
      message: "This run ends here and won't be saved.",
      color: context.gt.secondary,
      actions: [
        ('KEEP PLAYING', false, Icons.arrow_back_rounded),
        ('ABANDON', true, Icons.logout_rounded),
      ],
    );
    if (!mounted) return;
    if (leave == true) {
      Navigator.of(context).pop();
    } else {
      _refocus();
    }
  }

  KeyEventResult _onKey(KeyEvent e) {
    final enter = e is KeyDownEvent &&
        (e.logicalKey == LogicalKeyboardKey.enter || e.logicalKey == LogicalKeyboardKey.numpadEnter);
    switch (_phase) {
      case RunPhase.room:
        return _choice.currentState?.onKey(e) ?? KeyEventResult.ignored;
      case RunPhase.intro || RunPhase.result || RunPhase.merchant:
        if (enter) {
          _continue();
          return KeyEventResult.handled;
        }
      default:
        break;
    }
    return KeyEventResult.ignored;
  }

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final flavor = RunFlavor.of(t);
    final codeRoom = _phase == RunPhase.room && run.current.type == RoomType.code;

    return GameScreen(
      key: _screen,
      onBack: _quit,
      onKey: _onKey,
      maxWidth: codeRoom ? 1320 : 1000,
      dim: 0.55,
      hint: switch (_phase) {
        RunPhase.room when codeRoom => 'ESC  ABANDON RUN',
        RunPhase.room => 'A–E PICK   ENTER SUBMIT   ESC ABANDON',
        RunPhase.summary => 'ESC  BACK',
        _ => 'ENTER  CONTINUE    ESC  ABANDON',
      },
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          if (_phase != RunPhase.summary) ...[
            _Hud(run: run, flavor: flavor),
            const SizedBox(height: 18),
          ],
          AnimatedSwitcher(
            duration: const Duration(milliseconds: 280),
            transitionBuilder: (child, a) => FadeTransition(
              opacity: a,
              child: SlideTransition(
                position: Tween(begin: const Offset(0.03, 0), end: Offset.zero).animate(a),
                child: child,
              ),
            ),
            child: KeyedSubtree(
              key: ValueKey('$_phase-$_roomKey'),
              child: switch (_phase) {
                RunPhase.intro => _intro(t, flavor),
                RunPhase.room => _room(flavor),
                RunPhase.result => _result(t, flavor),
                RunPhase.merchant => _MerchantView(run: run, flavor: flavor, onLeave: _continue, onBuy: () => setState(() {})),
                RunPhase.summary => _Summary(run: run, flavor: flavor),
              },
            ),
          ),
        ],
      ),
    );
  }

  Widget _room(RunFlavor flavor) {
    final room = run.current;
    if (room.type == RoomType.code) {
      return CodeRoomView(
        room: room,
        run: run,
        onDone: _done,
        demoStep: widget.demoCodeStep,
        demoCode: widget.demoCode,
        demoReport: widget.demoReport,
      );
    }
    return ChoiceRoomView(key: _choice, room: room, run: run, onDone: _done, flavor: flavor);
  }

  Widget _intro(GameTheme t, RunFlavor flavor) {
    final boss = run.inBoss;
    final title = boss ? run.boss.title ?? 'BOSS' : 'FLOOR ${run.floor + 1}';
    final sub = boss ? flavor.bossLine : flavor.floorNames[run.floor.clamp(0, flavor.floorNames.length - 1)];
    final color = boss ? t.secondary : t.primary;
    return Column(children: [
      const SizedBox(height: 30),
      Text(boss ? 'BOSS' : flavor.roomWord, style: t.mono(size: 18, color: t.textDim).copyWith(letterSpacing: 8)),
      const SizedBox(height: 8),
      Text(title.toUpperCase(),
              textAlign: TextAlign.center, style: t.display(size: boss ? 50 : 64, spacing: 6, color: color, shadows: t.glow(color)))
          .animate()
          .fadeIn(duration: 400.ms)
          .scale(begin: const Offset(1.3, 1.3), curve: Curves.easeOutBack, duration: 600.ms),
      const SizedBox(height: 10),
      Text(sub, textAlign: TextAlign.center, style: t.mono(size: 20, color: t.subtitleColor).copyWith(letterSpacing: 3))
          .animate()
          .fadeIn(delay: 350.ms),
      const SizedBox(height: 26),
      Panel(
        width: 640,
        color: color,
        child: Column(children: [
          Text(
            boss ? run.boss.prompt : (run.floor == 0 ? flavor.story : '${run.floors[run.floor].length} rooms on this floor. Spend wisely between them.'),
            textAlign: TextAlign.center,
            style: t.body(size: 19),
          ),
          if (boss) ...[
            const SizedBox(height: 12),
            Text('${run.boss.stages.length} stages. Each missed stage costs a life.', style: t.mono(size: 15, color: t.warn)),
          ],
          const SizedBox(height: 14),
          Wrap(alignment: WrapAlignment.center, spacing: 8, runSpacing: 8, children: [
            for (final r in boss ? run.boss.stages : run.floors[run.floor]) Tag(r.type.label, color: r.type.isQuick ? t.textDim : t.primary),
          ]),
        ]),
      ).animate().fadeIn(delay: 500.ms).slideY(begin: 0.1),
      const SizedBox(height: 26),
      GameButton(label: boss ? 'FACE THE BOSS' : 'ENTER', icon: Icons.login_rounded, width: 300, selected: true, sound: Sfx.start, onPressed: _continue)
          .animate()
          .fadeIn(delay: 700.ms),
    ]);
  }

  Widget _result(GameTheme t, RunFlavor flavor) {
    final r = _last!;
    final (label, color, icon) = switch (r.outcome) {
      Outcome.cleared => ('${flavor.roomWord} CLEARED', t.good, Icons.lock_open_rounded),
      Outcome.missed => ('${flavor.roomWord} HELD', t.miss, Icons.heart_broken_rounded),
      Outcome.skipped => ('SKIPPED', t.warn, Icons.fast_forward_rounded),
    };
    final next = run.lives <= 0
        ? 'SEE RESULTS'
        : run.inBoss
            ? (run.bossStage + 1 >= run.boss.stages.length ? 'FINISH' : 'NEXT STAGE')
            : 'TO THE ${flavor.merchant}';

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Panel(
        color: color,
        child: Column(children: [
          Icon(icon, size: 54, color: color).animate().scale(begin: const Offset(0.3, 0.3), curve: Curves.easeOutBack, duration: 500.ms),
          const SizedBox(height: 8),
          Text(label, style: t.display(size: 34, color: color, shadows: t.glow(color))),
          const SizedBox(height: 8),
          if (r.outcome == Outcome.missed)
            Text('-1 ${flavor.lifeName.toUpperCase()}   ·   ${missLine(run.results.length)}',
                textAlign: TextAlign.center, style: t.body(size: 17, color: t.text)),
          if (r.bonuses.isNotEmpty) ...[
            const SizedBox(height: 10),
            Wrap(alignment: WrapAlignment.center, spacing: 8, runSpacing: 8, children: [
              for (final b in r.bonuses) Tag(b, color: t.warn),
            ]),
          ],
          if (r.credits > 0) ...[
            const SizedBox(height: 12),
            Row(mainAxisAlignment: MainAxisAlignment.center, children: [
              Icon(flavor.currencyIcon, color: t.warn),
              const SizedBox(width: 8),
              Text('+${r.credits} ${flavor.currency}', style: t.display(size: 26, color: t.warn, shadows: t.glow(t.warn, strength: 0.6))),
            ]).animate().fadeIn(delay: 300.ms).slideY(begin: 0.4),
          ],
        ]),
      ),
      if (r.outcome != Outcome.skipped) ...[
        const SizedBox(height: 16),
        _answerReview(t, r),
      ],
      const SizedBox(height: 20),
      Center(
        child: GameButton(label: next, icon: Icons.arrow_forward_rounded, width: 340, selected: true, onPressed: _continue),
      ),
    ]);
  }

  /// Shows the right answer and why.
  Widget _answerReview(GameTheme t, RoomResult r) {
    final room = r.room;
    final children = <Widget>[];
    if (room.type == RoomType.spotBug) {
      children.add(CodeBlock(
        code: room.code ?? '',
        language: room.language,
        good: room.answers,
        bad: {for (final p in r.picked) if (!room.answers.contains(p)) p},
      ));
    } else if (room.type == RoomType.code) {
      final lang = room.langs[run.config.language];
      if (lang != null && r.outcome == Outcome.missed) {
        children.addAll([
          const SectionLabel('One working solution'),
          CodeBlock(code: lang.solution.trimRight(), language: run.config.language, fontSize: 14),
        ]);
      }
    } else {
      for (final (i, c) in room.choices.indexed) {
        final right = room.answers.contains(i), mine = r.picked.contains(i);
        if (!right && !mine) continue;
        children.add(Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: ChoiceTile(
            index: i,
            text: c,
            state: right ? ChoiceState.correct : ChoiceState.missed,
            note: mine ? 'YOUR PICK' : 'ANSWER',
          ),
        ));
      }
    }
    return Panel(
      padding: const EdgeInsets.all(18),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        ...children,
        if (room.explanation.isNotEmpty)
          InfoNote(icon: Icons.school_outlined, color: t.primary, title: 'Why', body: room.explanation),
      ]),
    );
  }
}

String missLine(int i) => const [
      "Close one. That's a common trap.",
      'Good attempt. Note the clue for next time.',
      "Lots of people miss this one. Now you won't.",
      'Almost. The explanation below flips it.',
    ][i % 4];

class _Hud extends StatelessWidget {
  const _Hud({required this.run, required this.flavor});
  final RunState run;
  final RunFlavor flavor;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final maxLives = run.config.difficulty.lives;
    return Panel(
      padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 12),
      child: Wrap(
        alignment: WrapAlignment.spaceBetween,
        crossAxisAlignment: WrapCrossAlignment.center,
        runSpacing: 10,
        spacing: 20,
        children: [
          Text(run.positionLabel, style: t.display(size: 16, spacing: 2, color: run.inBoss ? t.secondary : t.text)),
          Row(mainAxisSize: MainAxisSize.min, children: [
            for (var i = 0; i < (run.lives > maxLives ? run.lives : maxLives); i++)
              Padding(
                padding: const EdgeInsets.only(right: 3),
                child: Icon(flavor.lifeIcon, size: 22, color: i < run.lives ? t.miss : t.textDim.withValues(alpha: 0.3)),
              ),
          ]),
          Row(mainAxisSize: MainAxisSize.min, children: [
            Icon(flavor.currencyIcon, size: 20, color: t.warn),
            const SizedBox(width: 6),
            Text('${run.credits} ${flavor.currency}', style: t.mono(size: 18, color: t.warn)),
          ]),
          if (run.streak >= 2)
            Tag('STREAK ${run.streak}${run.multiplier > 1 ? '  ×${run.multiplier == 2 ? '2' : '1.5'}' : ''}', color: t.good, filled: true),
          Text('${CodeBlock.languageLabel(run.config.language)} · ${run.config.difficulty.label}', style: t.mono(size: 14, color: t.textDim)),
        ],
      ),
    );
  }
}

class _MerchantView extends StatelessWidget {
  const _MerchantView({required this.run, required this.flavor, required this.onLeave, required this.onBuy});
  final RunState run;
  final RunFlavor flavor;
  final VoidCallback onLeave, onBuy;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(flavor.merchant, textAlign: TextAlign.center, style: t.display(size: 40, spacing: 5, color: t.warn, shadows: t.glow(t.warn)))
          .animate()
          .fadeIn()
          .slideY(begin: -0.2),
      const SizedBox(height: 6),
      Text(flavor.merchantLine, textAlign: TextAlign.center, style: t.mono(size: 17, color: t.subtitleColor)),
      const SizedBox(height: 22),
      Wrap(alignment: WrapAlignment.center, spacing: 14, runSpacing: 14, children: [
        for (final (i, item) in run.stock.indexed)
          _ShopCard(run: run, item: item, flavor: flavor, onBuy: onBuy).animate().fadeIn(delay: (70 * i).ms).slideY(begin: 0.15),
      ]),
      const SizedBox(height: 22),
      if (run.inventory.values.any((v) => v > 0))
        Center(
          child: Wrap(spacing: 8, runSpacing: 8, alignment: WrapAlignment.center, children: [
            Text('YOUR BAG', style: t.mono(size: 14, color: t.textDim)),
            for (final e in run.inventory.entries)
              if (e.value > 0) Tag('${e.key.label} ×${e.value}', color: t.warn),
          ]),
        ),
      const SizedBox(height: 22),
      Center(
        child: GameButton(label: 'LEAVE', icon: Icons.arrow_forward_rounded, width: 260, selected: true, onPressed: onLeave),
      ),
    ]);
  }
}

class _ShopCard extends StatefulWidget {
  const _ShopCard({required this.run, required this.item, required this.flavor, required this.onBuy});
  final RunState run;
  final Item item;
  final RunFlavor flavor;
  final VoidCallback onBuy;

  @override
  State<_ShopCard> createState() => _ShopCardState();
}

class _ShopCardState extends State<_ShopCard> {
  bool _hover = false;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final run = widget.run, item = widget.item;
    final price = run.priceOf(item);
    final afford = run.credits >= price;
    final c = item == Item.skip ? t.secondary : (item == Item.extraLife ? t.miss : t.warn);
    return MouseRegion(
      cursor: afford ? SystemMouseCursors.click : SystemMouseCursors.basic,
      onEnter: (_) => setState(() => _hover = true),
      onExit: (_) => setState(() => _hover = false),
      child: GestureDetector(
        onTap: () {
          if (run.buy(item)) {
            AudioService.instance.playSfx(Sfx.start);
            widget.onBuy();
          } else {
            AudioService.instance.playSfx(Sfx.back);
          }
        },
        child: AnimatedScale(
          scale: _hover && afford ? 1.04 : 1,
          duration: const Duration(milliseconds: 140),
          child: Opacity(
            opacity: afford ? 1 : 0.45,
            child: Panel(
              width: 178,
              color: c,
              padding: const EdgeInsets.all(16),
              child: Column(children: [
                Icon(itemIcon(item), size: 38, color: c),
                const SizedBox(height: 10),
                Text(item.label.toUpperCase(), textAlign: TextAlign.center, style: t.display(size: 14, spacing: 1, color: t.text)),
                const SizedBox(height: 8),
                SizedBox(
                  height: 58,
                  child: Text(item.description, textAlign: TextAlign.center, style: t.body(size: 14, color: t.textDim, height: 1.3)),
                ),
                const SizedBox(height: 8),
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
                  color: c.withValues(alpha: 0.2),
                  child: Row(mainAxisSize: MainAxisSize.min, children: [
                    Icon(widget.flavor.currencyIcon, size: 16, color: c),
                    const SizedBox(width: 6),
                    Text('$price', style: t.mono(size: 17, color: c)),
                  ]),
                ),
                if (run.owned(item) > 0) ...[
                  const SizedBox(height: 6),
                  Text('OWNED ×${run.owned(item)}', style: t.mono(size: 12, color: t.textDim)),
                ],
              ]),
            ),
          ),
        ),
      ),
    );
  }
}

class _Summary extends StatelessWidget {
  const _Summary({required this.run, required this.flavor});
  final RunState run;
  final RunFlavor flavor;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final won = run.won;
    final color = won ? t.good : t.miss;
    final store = BreachStore.instance;
    final missed = [for (final r in run.results) if (r.outcome == Outcome.missed) r];

    Widget tile(String label, String value, Color c) => Panel(
          color: c,
          width: 176,
          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 14),
          child: Column(children: [
            Text(value, style: t.display(size: 30, color: c, shadows: t.glow(c, strength: 0.5))),
            const SizedBox(height: 4),
            Text(label.toUpperCase(), textAlign: TextAlign.center, style: t.mono(size: 13, color: t.textDim)),
          ]),
        );

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(won ? 'BREACH COMPLETE' : 'RUN OVER',
              textAlign: TextAlign.center, style: t.display(size: 56, spacing: 6, color: color, shadows: t.glow(color)))
          .animate()
          .fadeIn()
          .scale(begin: const Offset(1.3, 1.3), curve: Curves.easeOutBack),
      const SizedBox(height: 6),
      Text(
        won ? 'You beat ${run.boss.title}.' : 'Reached ${run.inBoss ? 'the boss' : 'floor ${run.floor + 1}'}. Every miss below is something you now know.',
        textAlign: TextAlign.center,
        style: t.body(size: 19),
      ),
      const SizedBox(height: 22),
      Wrap(alignment: WrapAlignment.center, spacing: 14, runSpacing: 14, children: [
        tile(run.inBoss || won ? 'Reached' : 'Floor reached', run.inBoss || won ? 'BOSS' : '${run.floor + 1}', t.primary),
        tile('Rooms cleared', '${run.cleared}', t.good),
        tile('Missed', '${run.missedCount}', missed.isEmpty ? t.good : t.miss),
        tile('XP earned', '+${run.earned}', t.warn),
        tile('Level', '${store.level}', t.secondary),
      ]).animate().fadeIn(delay: 300.ms),
      if (missed.isNotEmpty) ...[
        const SizedBox(height: 24),
        Panel(
          color: t.miss,
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            SectionLabel('Review what you missed', color: t.miss),
            for (final m in missed) _MissedRow(result: m, language: run.config.language),
          ]),
        ).animate().fadeIn(delay: 450.ms),
      ],
      const SizedBox(height: 26),
      ButtonRow(children: [
        GameButton(
          label: 'RUN AGAIN',
          icon: Icons.replay_rounded,
          width: 260,
          selected: true,
          sound: Sfx.start,
          onPressed: () {
            final next = RunState.generate(run.config, RoomBank.instance.all);
            Navigator.of(context).pushReplacement(GlitchRoute<void>(RunScreen(run: next)));
          },
        ),
        GameButton(
          label: 'BREACH MENU',
          icon: Icons.home_rounded,
          width: 260,
          sound: Sfx.back,
          onPressed: () => Navigator.of(context).pop(),
        ),
      ]),
    ]);
  }
}

class _MissedRow extends StatelessWidget {
  const _MissedRow({required this.result, required this.language});
  final RoomResult result;
  final String language;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final room = result.room;
    final answer = switch (room.type) {
      RoomType.code => 'Solution shown in the room result.',
      RoomType.spotBug => 'Bug on line ${room.answers.join(' / ')}',
      _ => [for (final a in room.answers) room.choices[a]].join('  ·  '),
    };
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Tag(room.type.label, color: t.secondary),
          const SizedBox(width: 10),
          Expanded(child: Text(room.title ?? room.prompt, maxLines: 2, overflow: TextOverflow.ellipsis, style: t.body(size: 16, weight: FontWeight.w700))),
        ]),
        const SizedBox(height: 6),
        Text('Answer: $answer', style: t.body(size: 15, color: t.good)),
        if (room.explanation.isNotEmpty) Text(room.explanation, style: t.body(size: 15, color: t.textDim)),
      ]),
    );
  }
}

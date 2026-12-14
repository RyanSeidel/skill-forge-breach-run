import 'package:flutter/services.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:material_ui/material_ui.dart';

import '../../breach/flavor.dart';
import '../../breach/room.dart';
import '../../breach/run_state.dart';
import '../../services/audio_service.dart';
import '../../themes/game_theme.dart';
import '../../widgets/code_block.dart';
import '../../widgets/game_button.dart';
import '../../widgets/quiz_ui.dart';

/// What a room view reports back to the run screen.
class RoomCompletion {
  const RoomCompletion({
    required this.correct,
    this.skipped = false,
    this.picked = const {},
    this.clarifyBonus = 0,
    this.complexityBonus = 0,
    this.firstTry = false,
  });
  final bool correct, skipped, firstTry;
  final Set<int> picked;
  final int clarifyBonus, complexityBonus;
}

/// Banner above every room: type, skill, difficulty pips.
class RoomBanner extends StatelessWidget {
  const RoomBanner({super.key, required this.room, this.title});
  final Room room;
  final String? title;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    return Wrap(
      spacing: 10,
      runSpacing: 8,
      crossAxisAlignment: WrapCrossAlignment.center,
      children: [
        Tag(room.type.label, color: t.secondary, filled: true),
        Tag(room.skill.toUpperCase(), color: t.primary),
        Row(mainAxisSize: MainAxisSize.min, children: [
          for (var i = 0; i < 3; i++)
            Container(
              width: 10,
              height: 10,
              margin: const EdgeInsets.only(right: 4),
              color: i < room.difficulty ? t.warn : t.textDim.withValues(alpha: 0.3),
            ),
        ]),
        if (title != null) Text(title!, style: t.display(size: 18, spacing: 2, shadows: t.glow(t.primary, strength: 0.5))),
      ],
    );
  }
}

/// Merchant items the player owns that work in this room.
class ItemBar extends StatelessWidget {
  const ItemBar({super.key, required this.run, required this.usable, required this.onUse});
  final RunState run;
  final Set<Item> usable;
  final ValueChanged<Item> onUse;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final owned = [for (final i in Item.values) if (run.owned(i) > 0 && i != Item.extraLife) i];
    if (owned.isEmpty) return const SizedBox.shrink();
    return Padding(
      padding: const EdgeInsets.only(top: 14),
      child: Wrap(
        spacing: 8,
        runSpacing: 8,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          Text('ITEMS', style: t.mono(size: 14, color: t.textDim)),
          for (final i in owned)
            _ItemChip(item: i, count: run.owned(i), enabled: usable.contains(i), onTap: () => onUse(i)),
        ],
      ),
    );
  }
}

class _ItemChip extends StatelessWidget {
  const _ItemChip({required this.item, required this.count, required this.enabled, required this.onTap});
  final Item item;
  final int count;
  final bool enabled;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final c = item == Item.skip ? t.secondary : t.warn;
    final chip = Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
      decoration: BoxDecoration(
        color: c.withValues(alpha: enabled ? 0.18 : 0.05),
        border: Border.all(color: c.withValues(alpha: enabled ? 0.9 : 0.3)),
      ),
      child: Row(mainAxisSize: MainAxisSize.min, children: [
        Icon(itemIcon(item), size: 16, color: enabled ? c : t.textDim),
        const SizedBox(width: 6),
        Text('${item.label}  ×$count', style: t.mono(size: 14, color: enabled ? c : t.textDim)),
      ]),
    );
    if (!enabled) return Tooltip(message: 'Not usable in this room', child: chip);
    return Tooltip(
      message: item.description,
      child: MouseRegion(
        cursor: SystemMouseCursors.click,
        child: GestureDetector(
          onTap: () {
            AudioService.instance.playSfx(Sfx.click);
            onTap();
          },
          child: chip,
        ),
      ),
    );
  }
}

IconData itemIcon(Item i) => switch (i) {
      Item.nudge => Icons.lightbulb_outline_rounded,
      Item.revealTest => Icons.visibility_rounded,
      Item.pseudocode => Icons.notes_rounded,
      Item.fiftyFifty => Icons.call_split_rounded,
      Item.halfCode => Icons.code_rounded,
      Item.extraSubmit => Icons.replay_rounded,
      Item.extraLife => Icons.favorite_rounded,
      Item.skip => Icons.fast_forward_rounded,
    };

/// A shown hint or other item effect.
class InfoNote extends StatelessWidget {
  const InfoNote({super.key, required this.icon, required this.title, required this.body, this.color, this.mono = false});
  final IconData icon;
  final String title, body;
  final Color? color;
  final bool mono;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final c = color ?? t.warn;
    return Container(
      margin: const EdgeInsets.only(top: 12),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(color: c.withValues(alpha: 0.1), border: Border(left: BorderSide(color: c, width: 3))),
      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Icon(icon, color: c, size: 22),
        const SizedBox(width: 12),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(title, style: t.body(size: 16, weight: FontWeight.w700, color: c)),
            const SizedBox(height: 4),
            Text(body, style: mono ? CodeBlock.style(14, t.text) : t.body(size: 16)),
          ]),
        ),
      ]).animate().fadeIn(duration: 250.ms).slideX(begin: 0.03),
    );
  }
}

/// Every room answered by picking: quick rooms, Story, Break It,
/// Architecture, Blueprint, AI Review, and Spot the Bug (click a line).
class ChoiceRoomView extends StatefulWidget {
  const ChoiceRoomView({super.key, required this.room, required this.run, required this.onDone, this.flavor});
  final Room room;
  final RunState run;
  final ValueChanged<RoomCompletion> onDone;
  final RunFlavor? flavor;

  @override
  State<ChoiceRoomView> createState() => ChoiceRoomViewState();
}

class ChoiceRoomViewState extends State<ChoiceRoomView> {
  final Set<int> picked = {};
  final Set<int> removed = {};
  bool hint = false;

  Room get r => widget.room;
  bool get spot => r.type == RoomType.spotBug;

  /// Break It and multi-answer rooms let you pick several.
  bool get multi => r.multi || r.type == RoomType.breakIt;

  void pick(int i) {
    if (removed.contains(i)) return;
    setState(() {
      if (spot || !multi) {
        picked
          ..clear()
          ..add(i);
      } else if (!picked.remove(i)) {
        picked.add(i);
      }
    });
  }

  void submit() {
    if (picked.isEmpty) return;
    final correct = spot ? r.answers.contains(picked.first) : r.isCorrect(picked);
    widget.onDone(RoomCompletion(correct: correct, picked: Set.of(picked)));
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
          hint = true;
        case Item.fiftyFifty:
          final wrong = [for (var c = 0; c < r.choices.length; c++) if (!r.answers.contains(c)) c]..shuffle(widget.run.rng);
          removed.addAll(wrong.take((wrong.length / 2).ceil()));
          picked.removeAll(removed);
        default:
          break;
      }
    });
  }

  /// Keyboard: A–E / 1–5 pick, Enter submits. Called by the run screen.
  KeyEventResult onKey(KeyEvent e) {
    if (e is! KeyDownEvent) return KeyEventResult.ignored;
    final k = e.logicalKey;
    if (k == LogicalKeyboardKey.enter || k == LogicalKeyboardKey.numpadEnter) {
      submit();
      return KeyEventResult.handled;
    }
    if (spot) return KeyEventResult.ignored;
    const letters = 'abcde', digits = '12345';
    final label = k.keyLabel.toLowerCase();
    var idx = letters.indexOf(label);
    if (idx < 0) idx = digits.indexOf(label);
    if (label.length == 1 && idx >= 0 && idx < r.choices.length) {
      AudioService.instance.playSfx(Sfx.blip);
      pick(idx);
      return KeyEventResult.handled;
    }
    return KeyEventResult.ignored;
  }

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final usable = {
      if (r.hint != null && !hint) Item.nudge,
      if (!spot && r.choices.length >= 3 && removed.isEmpty) Item.fiftyFifty,
      Item.skip,
    };
    final need = multi && r.type != RoomType.breakIt ? r.answers.length : 0;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Panel(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              RoomBanner(room: r),
              const SizedBox(height: 14),
              Text(r.prompt, style: t.body(size: 21, height: 1.45)),
              if (need > 0) ...[
                const SizedBox(height: 6),
                Text('Pick $need.', style: t.body(size: 16, color: t.warn, weight: FontWeight.w700)),
              ],
              if (r.type == RoomType.breakIt) ...[
                const SizedBox(height: 6),
                Text('Select every input that breaks it.', style: t.body(size: 16, color: t.warn, weight: FontWeight.w700)),
              ],
              if (hint) InfoNote(icon: Icons.lightbulb_outline_rounded, title: 'Nudge', body: r.hint!),
            ],
          ),
        ),
        const SizedBox(height: 14),
        if (r.solutions.isNotEmpty) ...[
          LayoutBuilder(builder: (context, c) {
            // Side by side only if the longest line fits its column
            // (JetBrains Mono is ~0.6em wide, plus ~70px for numbers/padding).
            final longest = r.solutions
                .expand((s) => s.code.split('\n'))
                .fold<int>(0, (m, l) => l.length > m ? l.length : m);
            final n = r.solutions.length;
            final colW = (c.maxWidth - 12 * (n - 1)) / n;
            final wide = n <= 3 && longest * 13 * 0.6 + 70 <= colW;
            final blocks = [
              for (final s in r.solutions)
                Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text('SOLUTION ${s.label}', style: t.mono(size: 15, color: t.primary)),
                  const SizedBox(height: 6),
                  CodeBlock(code: s.code, language: r.language, fontSize: 13),
                ]),
            ];
            return wide
                ? Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    for (final (i, b) in blocks.indexed) ...[
                      if (i > 0) const SizedBox(width: 12),
                      Expanded(child: b),
                    ],
                  ])
                : Column(children: [
                    for (final b in blocks) Padding(padding: const EdgeInsets.only(bottom: 12), child: b),
                  ]);
          }),
          const SizedBox(height: 14),
        ],
        if (r.code != null && r.solutions.isEmpty) ...[
          CodeBlock(
            code: r.code!,
            language: r.language ?? (r.type == RoomType.sql ? 'SQL' : null),
            onLineTap: spot ? pick : null,
            picked: spot && picked.isNotEmpty ? picked.first : null,
          ),
          const SizedBox(height: 14),
        ],
        if (!spot)
          for (final (c, text) in r.choices.indexed) ...[
            AnimatedOpacity(
              duration: const Duration(milliseconds: 250),
              opacity: removed.contains(c) ? 0.25 : 1,
              child: ChoiceTile(
                index: c,
                text: text,
                state: picked.contains(c) ? ChoiceState.selected : ChoiceState.normal,
                onTap: removed.contains(c) ? null : () => pick(c),
              ),
            ).animate().fadeIn(delay: (50 * c).ms, duration: 220.ms),
            const SizedBox(height: 10),
          ],
        ItemBar(run: widget.run, usable: usable, onUse: _use),
        const SizedBox(height: 18),
        Center(
          child: GameButton(
            label: spot ? 'THIS LINE' : 'SUBMIT',
            icon: Icons.check_rounded,
            width: 260,
            selected: picked.isNotEmpty,
            onPressed: submit,
          ),
        ),
      ],
    );
  }
}

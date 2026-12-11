import 'package:flutter_animate/flutter_animate.dart';
import 'package:material_ui/material_ui.dart';

import '../services/audio_service.dart';
import '../theme.dart';

/// Cut-corner neon button: glows, grows and shimmers when hovered or
/// keyboard-selected, with hover and click sounds.
class NeonButton extends StatefulWidget {
  const NeonButton({
    super.key,
    required this.label,
    required this.onPressed,
    this.icon,
    this.selected = false,
    this.onHover,
    this.color = AppColors.cyan,
    this.width = 380,
    this.sound = Sfx.click,
  });

  final String label;
  final VoidCallback onPressed;
  final IconData? icon;
  final bool selected;
  final VoidCallback? onHover;
  final Color color;
  final double width;
  final Sfx sound;

  @override
  State<NeonButton> createState() => _NeonButtonState();
}

class _NeonButtonState extends State<NeonButton> {
  bool _hover = false;
  bool _pressed = false;

  bool get _active => widget.selected || _hover;

  Future<void> _press() async {
    AudioService.instance.playSfx(widget.sound);
    setState(() => _pressed = true);
    await Future<void>.delayed(const Duration(milliseconds: 110));
    if (!mounted) return;
    setState(() => _pressed = false);
    widget.onPressed();
  }

  @override
  Widget build(BuildContext context) {
    final c = widget.color;
    final active = _active;

    Widget content = Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        AnimatedOpacity(
          duration: const Duration(milliseconds: 150),
          opacity: active ? 1 : 0,
          child: Text('▶ ',
              style: displayFont(size: 14, color: c, shadows: neonGlow(c))),
        ),
        if (widget.icon != null) ...[
          Icon(widget.icon,
              size: 20, color: active ? Colors.white : c.withValues(alpha: 0.8)),
          const SizedBox(width: 14),
        ],
        Text(
          widget.label,
          style: displayFont(
            size: 17,
            spacing: 3,
            weight: FontWeight.w700,
            color: active ? Colors.white : AppColors.text.withValues(alpha: 0.85),
            shadows: active ? neonGlow(c, strength: 0.8) : null,
          ),
        ),
      ],
    );

    if (active) {
      content = content
          .animate(onPlay: (ctl) => ctl.repeat())
          .shimmer(
              duration: 1400.ms,
              delay: 300.ms,
              color: Colors.white.withValues(alpha: 0.6));
    }

    return MouseRegion(
      cursor: SystemMouseCursors.click,
      onEnter: (_) {
        setState(() => _hover = true);
        if (!widget.selected) AudioService.instance.playSfx(Sfx.hover);
        widget.onHover?.call();
      },
      onExit: (_) => setState(() => _hover = false),
      child: GestureDetector(
        onTap: _press,
        child: AnimatedScale(
          scale: _pressed ? 0.96 : (active ? 1.05 : 1.0),
          duration: const Duration(milliseconds: 140),
          curve: Curves.easeOutBack,
          child: AnimatedContainer(
            duration: const Duration(milliseconds: 180),
            width: widget.width,
            padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 16),
            decoration: ShapeDecoration(
              color: _pressed
                  ? c.withValues(alpha: 0.45)
                  : active
                      ? c.withValues(alpha: 0.16)
                      : AppColors.panel,
              shape: BeveledRectangleBorder(
                borderRadius: BorderRadius.circular(12),
                side: BorderSide(
                  color: active ? c : c.withValues(alpha: 0.3),
                  width: active ? 2 : 1,
                ),
              ),
              shadows: active
                  ? [
                      BoxShadow(
                          color: c.withValues(alpha: 0.5),
                          blurRadius: 26,
                          spreadRadius: 1),
                    ]
                  : const [],
            ),
            child: content,
          ),
        ),
      ),
    );
  }
}

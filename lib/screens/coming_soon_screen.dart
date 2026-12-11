import 'package:flutter/services.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:material_ui/material_ui.dart';

import '../services/audio_service.dart';
import '../themes/game_theme.dart';
import '../widgets/game_button.dart';
import '../widgets/glitch_text.dart';
import '../widgets/themed_backdrop.dart';

/// Placeholder for game modes that need the question bank.
class ComingSoonScreen extends StatelessWidget {
  const ComingSoonScreen({super.key, required this.title});

  final String title;

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    void back() => Navigator.of(context).pop();

    return Scaffold(
      body: CallbackShortcuts(
        bindings: {
          const SingleActivator(LogicalKeyboardKey.escape): () {
            AudioService.instance.playSfx(Sfx.back);
            back();
          },
        },
        child: Focus(
          autofocus: true,
          child: Stack(
            fit: StackFit.expand,
            children: [
              const ThemedBackground(dim: 0.3),
              Center(
                child: FittedBox(
                  fit: BoxFit.scaleDown,
                  child: Padding(
                    padding: const EdgeInsets.all(32),
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        GlitchText(title, style: t.display(size: 52)),
                        const SizedBox(height: 16),
                        Text(
                          '// MODULE UNDER CONSTRUCTION',
                          style: t.mono(size: 18, color: t.warn)
                              .copyWith(shadows: t.glow(t.warn, strength: 0.5)),
                        )
                            .animate(onPlay: (c) => c.repeat(reverse: true))
                            .fade(begin: 0.35, duration: 700.ms),
                        const SizedBox(height: 10),
                        Text(
                          'Plug in the question bank to unlock this mode.',
                          style: Theme.of(context).textTheme.titleMedium?.copyWith(
                              color: t.text, shadows: t.glow(t.bg, strength: 0.6)),
                        ),
                        const SizedBox(height: 44),
                        GameButton(
                          label: 'BACK',
                          icon: Icons.arrow_back_rounded,
                          width: 240,
                          sound: Sfx.back,
                          selected: true,
                          onPressed: back,
                        ).animate().fadeIn(delay: 250.ms).slideY(begin: 0.4),
                      ],
                    ),
                  ),
                ),
              ),
              Positioned(
                left: 24,
                bottom: 18,
                child: Text('ESC  BACK',
                    style: t.mono(size: 13, color: t.textDim)),
              ),
              const ThemedOverlay(),
            ],
          ),
        ),
      ),
    );
  }
}

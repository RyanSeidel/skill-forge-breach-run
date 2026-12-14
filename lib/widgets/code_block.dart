import 'package:google_fonts/google_fonts.dart';
import 'package:material_ui/material_ui.dart';

import '../services/audio_service.dart';
import '../themes/game_theme.dart';

/// Monospace code with line numbers. Lines can be clickable (spot the bug)
/// and coloured: [picked] in the theme colour, [good] green, [bad] red.
class CodeBlock extends StatelessWidget {
  const CodeBlock({
    super.key,
    required this.code,
    this.language,
    this.onLineTap,
    this.picked,
    this.good = const {},
    this.bad = const {},
    this.fontSize = 15,
  });

  final String code;
  final String? language;
  final ValueChanged<int>? onLineTap; // 1-based
  final int? picked;
  final Set<int> good, bad;
  final double fontSize;

  static TextStyle style(double size, Color c) =>
      GoogleFonts.jetBrainsMono(fontSize: size, color: c, height: 1.5);

  static String languageLabel(String? l) => switch (l) {
        'python' => 'PYTHON',
        'cpp' => 'C++',
        'java' => 'JAVA',
        null => 'CODE',
        _ => l.toUpperCase(),
      };

  @override
  Widget build(BuildContext context) {
    final t = context.gt;
    final lines = code.split('\n');
    final numW = lines.length >= 10 ? 30.0 : 22.0;
    return Container(
      width: double.infinity,
      decoration: BoxDecoration(
        color: const Color(0xF2070A10),
        border: Border.all(color: t.primary.withValues(alpha: 0.35)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 5),
            color: t.primary.withValues(alpha: 0.12),
            child: Row(children: [
              for (final c in const [Color(0xFFFF5F56), Color(0xFFFFBD2E), Color(0xFF27C93F)])
                Container(width: 9, height: 9, margin: const EdgeInsets.only(right: 6), decoration: BoxDecoration(color: c, shape: BoxShape.circle)),
              const SizedBox(width: 8),
              Text(languageLabel(language), style: t.mono(size: 12, color: t.textDim)),
              const Spacer(),
              if (onLineTap != null) Text('CLICK A LINE', style: t.mono(size: 12, color: t.textDim)),
            ]),
          ),
          SingleChildScrollView(
            scrollDirection: Axis.horizontal,
            padding: const EdgeInsets.symmetric(vertical: 10),
            child: ConstrainedBox(
              constraints: const BoxConstraints(minWidth: 400),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  for (final (i, line) in lines.indexed) _line(t, i + 1, line, numW),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _line(GameTheme t, int n, String text, double numW) {
    final isGood = good.contains(n), isBad = bad.contains(n), isPicked = picked == n;
    final hl = isGood
        ? const Color(0xFF39FF88)
        : isBad
            ? t.miss
            : isPicked
                ? t.primary
                : null;
    final row = Container(
      color: hl?.withValues(alpha: 0.2),
      padding: const EdgeInsets.only(left: 6, right: 16),
      child: Row(
        children: [
          SizedBox(
            width: numW,
            child: Text('$n', textAlign: TextAlign.right, style: style(fontSize - 2, hl ?? const Color(0xFF5C6370))),
          ),
          Container(width: 2, height: fontSize * 1.5, margin: const EdgeInsets.symmetric(horizontal: 10), color: hl ?? Colors.transparent),
          Text(text.isEmpty ? ' ' : text, style: style(fontSize, const Color(0xFFDCE3EE))),
        ],
      ),
    );
    if (onLineTap == null) return row;
    return MouseRegion(
      cursor: SystemMouseCursors.click,
      child: GestureDetector(
        onTap: () {
          AudioService.instance.playSfx(Sfx.blip);
          onLineTap!(n);
        },
        child: row,
      ),
    );
  }
}

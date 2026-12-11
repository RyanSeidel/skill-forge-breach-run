import 'package:google_fonts/google_fonts.dart';
import 'package:material_ui/material_ui.dart';

/// Game name and version, shown on the loading screen and menu.
class AppInfo {
  static const title = 'SECURITY+ QUEST';
  static const subtitle = 'EXAM TRAINING SIMULATOR';
  static const version = 'v0.1.0';
}

class AppColors {
  static const bg = Color(0xFF05070F);
  static const bgDeep = Color(0xFF020308);
  static const panel = Color(0xE60A0F1E);
  static const cyan = Color(0xFF00F0FF);
  static const magenta = Color(0xFFFF2BD6);
  static const green = Color(0xFF39FF88);
  static const yellow = Color(0xFFFFD23F);
  static const red = Color(0xFFFF4D6D);
  static const text = Color(0xFFE6F1FF);
  static const textDim = Color(0xFF7F8BA8);
}

/// Headline font (titles, buttons).
TextStyle displayFont({
  double size = 48,
  Color color = AppColors.text,
  double spacing = 4,
  FontWeight weight = FontWeight.w800,
  List<Shadow>? shadows,
}) =>
    GoogleFonts.orbitron(
      fontSize: size,
      color: color,
      letterSpacing: spacing,
      fontWeight: weight,
      shadows: shadows,
    );

/// Monospace "terminal" font.
TextStyle monoFont({double size = 14, Color color = AppColors.cyan}) =>
    GoogleFonts.shareTechMono(fontSize: size, color: color);

/// Glow shadows for neon text.
List<Shadow> neonGlow(Color color, {double strength = 1}) => [
      Shadow(color: color.withValues(alpha: 0.9 * strength), blurRadius: 8),
      Shadow(color: color.withValues(alpha: 0.6 * strength), blurRadius: 24),
    ];

ThemeData buildTheme() {
  final base = ThemeData(brightness: Brightness.dark, useMaterial3: true);
  return base.copyWith(
    scaffoldBackgroundColor: AppColors.bg,
    colorScheme: base.colorScheme.copyWith(
      primary: AppColors.cyan,
      secondary: AppColors.magenta,
      surface: AppColors.bg,
    ),
    textTheme: GoogleFonts.rajdhaniTextTheme(base.textTheme)
        .apply(bodyColor: AppColors.text, displayColor: AppColors.text),
    sliderTheme: const SliderThemeData(
      activeTrackColor: AppColors.cyan,
      inactiveTrackColor: Color(0x3300F0FF),
      thumbColor: AppColors.cyan,
      overlayColor: Color(0x2200F0FF),
    ),
  );
}

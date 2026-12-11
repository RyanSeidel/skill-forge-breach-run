import 'dart:math';
import 'dart:ui' as ui;

import 'package:flutter/scheduler.dart';
import 'package:material_ui/material_ui.dart';

import '../theme.dart';

/// Global pointer position, normalized to -1..1 on each axis.
/// Updated by [PointerTracker] and used for parallax.
class Parallax {
  static final ValueNotifier<Offset> target = ValueNotifier(Offset.zero);
}

/// Wrap the app with this so every screen can do mouse parallax.
class PointerTracker extends StatelessWidget {
  const PointerTracker({super.key, required this.child});
  final Widget child;

  @override
  Widget build(BuildContext context) {
    void update(Offset pos) {
      final s = MediaQuery.sizeOf(context);
      if (s.isEmpty) return;
      Parallax.target.value =
          Offset(pos.dx / s.width * 2 - 1, pos.dy / s.height * 2 - 1);
    }

    return Listener(
      behavior: HitTestBehavior.translucent,
      onPointerHover: (e) => update(e.position),
      onPointerMove: (e) => update(e.position),
      child: child,
    );
  }
}

/// Animated synthwave/cyber background: perspective grid floor, falling
/// "data rain", glowing particles and a horizon glow, with mouse parallax.
class CyberBackground extends StatefulWidget {
  const CyberBackground({super.key, this.intensity = 1.0});

  /// 0..1, dims everything (e.g. 0.5 for the loading screen).
  final double intensity;

  @override
  State<CyberBackground> createState() => _CyberBackgroundState();
}

class _CyberBackgroundState extends State<CyberBackground>
    with SingleTickerProviderStateMixin {
  late final Ticker _ticker;
  final _frame = ValueNotifier<int>(0);
  double _time = 0;
  Offset _pointer = Offset.zero;
  final _scene = _Scene(Random(7));

  @override
  void initState() {
    super.initState();
    _ticker = createTicker((elapsed) {
      _time = elapsed.inMicroseconds / 1e6;
      _pointer = Offset.lerp(_pointer, Parallax.target.value, 0.05)!;
      _frame.value++;
    })
      ..start();
  }

  @override
  void dispose() {
    _ticker.dispose();
    _frame.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return RepaintBoundary(
      child: CustomPaint(
        size: Size.infinite,
        painter: _BackgroundPainter(
          repaint: _frame,
          scene: _scene,
          time: () => _time,
          pointer: () => _pointer,
          intensity: widget.intensity,
        ),
      ),
    );
  }
}

class _RainColumn {
  _RainColumn(Random r)
      : x = r.nextDouble(),
        speed = 50 + r.nextDouble() * 150,
        length = 6 + r.nextInt(16),
        phase = r.nextDouble() * 2000,
        seed = r.nextInt(1000),
        depth = 0.3 + r.nextDouble() * 0.7;
  final double x, speed, phase, depth;
  final int length, seed;
}

class _Particle {
  _Particle(Random r)
      : x = r.nextDouble(),
        y = r.nextDouble(),
        speed = 0.01 + r.nextDouble() * 0.04,
        size = 0.8 + r.nextDouble() * 2.2,
        twinkle = r.nextDouble() * pi * 2,
        magenta = r.nextDouble() < 0.3;
  final double x, y, speed, size, twinkle;
  final bool magenta;
}

class _Scene {
  _Scene(Random r)
      : rain = List.generate(70, (_) => _RainColumn(r)),
        particles = List.generate(70, (_) => _Particle(r));
  final List<_RainColumn> rain;
  final List<_Particle> particles;

  static const _glyphs = '01ABCDEF#\$%&<>/\\{}[]=+*';
  static const _cell = 16.0;

  // Cached text painters: [glyph][brightness level].
  static final List<List<TextPainter>> _painters = List.generate(
    _glyphs.length,
    (g) => List.generate(5, (level) {
      final color = level == 0
          ? const Color(0xFFCFFFFF)
          : AppColors.cyan.withValues(alpha: 0.55 - level * 0.1);
      return TextPainter(
        text: TextSpan(
          text: _glyphs[g],
          style: TextStyle(
            color: color,
            fontSize: 13,
            fontFamily: 'Consolas',
            fontFamilyFallback: const ['Courier New', 'monospace'],
            fontWeight: FontWeight.w600,
          ),
        ),
        textDirection: TextDirection.ltr,
      )..layout();
    }),
  );
}

class _BackgroundPainter extends CustomPainter {
  _BackgroundPainter({
    required Listenable repaint,
    required this.scene,
    required this.time,
    required this.pointer,
    required this.intensity,
  }) : super(repaint: repaint);

  final _Scene scene;
  final double Function() time;
  final Offset Function() pointer;
  final double intensity;

  @override
  void paint(Canvas canvas, Size size) {
    final t = time();
    final p = pointer();
    final w = size.width, h = size.height;

    // Base gradient.
    canvas.drawRect(
      Offset.zero & size,
      Paint()
        ..shader = ui.Gradient.linear(Offset.zero, Offset(0, h), [
          const Color(0xFF070B1C),
          AppColors.bg,
          const Color(0xFF12051C),
        ], [0, 0.55, 1]),
    );

    _paintRain(canvas, size, t, p);

    final horizon = h * 0.62 + p.dy * 10;
    final vanishX = w / 2 - p.dx * 40;

    // Horizon glow.
    canvas.drawRect(
      Rect.fromLTWH(0, horizon - h * 0.25, w, h * 0.5),
      Paint()
        ..shader = ui.Gradient.radial(
          Offset(vanishX, horizon),
          w * 0.55,
          [
            AppColors.magenta.withValues(alpha: 0.28 * intensity),
            AppColors.magenta.withValues(alpha: 0.0),
          ],
        ),
    );

    _paintGrid(canvas, size, t, horizon, vanishX);
    _paintParticles(canvas, size, t, p);

    // Horizon line.
    final line = Paint()
      ..color = AppColors.magenta.withValues(alpha: 0.9 * intensity)
      ..strokeWidth = 1.5;
    canvas.drawLine(Offset(0, horizon), Offset(w, horizon), line);
    canvas.drawLine(
      Offset(0, horizon),
      Offset(w, horizon),
      line
        ..strokeWidth = 6
        ..color = AppColors.magenta.withValues(alpha: 0.35 * intensity)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 8),
    );
  }

  void _paintGrid(
      Canvas canvas, Size size, double t, double horizon, double vanishX) {
    final w = size.width, h = size.height;
    canvas.save();
    canvas.clipRect(Rect.fromLTRB(0, horizon, w, h));

    final shader = ui.Gradient.linear(Offset(0, horizon), Offset(0, h), [
      AppColors.cyan.withValues(alpha: 0.0),
      AppColors.cyan.withValues(alpha: 0.55 * intensity),
      AppColors.magenta.withValues(alpha: 0.7 * intensity),
    ], [0, 0.45, 1]);
    final thin = Paint()
      ..shader = shader
      ..strokeWidth = 1.2;
    final glow = Paint()
      ..shader = shader
      ..strokeWidth = 4
      ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 4);

    // Horizontal lines rushing toward the viewer.
    const lines = 18;
    final scroll = (t * 0.35) % 1.0;
    for (var i = 0; i < lines; i++) {
      final z = (i + scroll) / lines; // 0 at horizon, 1 at bottom
      final y = horizon + (h - horizon) * pow(z, 2.4);
      for (final paint in [glow, thin]) {
        canvas.drawLine(Offset(0, y), Offset(w, y), paint);
      }
    }

    // Vertical lines converging on the vanishing point.
    for (var j = -16; j <= 16; j++) {
      final bottomX = w / 2 + j * w * 0.09;
      for (final paint in [glow, thin]) {
        canvas.drawLine(Offset(vanishX, horizon), Offset(bottomX, h), paint);
      }
    }
    canvas.restore();
  }

  void _paintRain(Canvas canvas, Size size, double t, Offset p) {
    final w = size.width, h = size.height * 0.66;
    const cell = _Scene._cell;
    final glyphCount = _Scene._glyphs.length;
    final bounds = Rect.fromLTWH(0, 0, size.width, h);
    if (intensity < 1) {
      canvas.saveLayer(
          bounds, Paint()..color = Colors.white.withValues(alpha: intensity));
    } else {
      canvas.save();
    }
    canvas.clipRect(bounds);
    for (final col in scene.rain) {
      final x = col.x * w - p.dx * 25 * col.depth;
      final span = h + col.length * cell;
      final head = (col.phase + t * col.speed * col.depth) % span;
      final flick = (t * 8).floor();
      for (var k = 0; k < col.length; k++) {
        final y = head - k * cell;
        if (y < -cell || y > h) continue;
        final level = k == 0 ? 0 : min(4, 1 + (k * 4 ~/ col.length));
        final g = (col.seed + k * 7 + (k.isEven ? flick : 0)) % glyphCount;
        _Scene._painters[g][level]
            .paint(canvas, Offset(x, y - p.dy * 10 * col.depth));
      }
    }
    canvas.restore();
  }

  void _paintParticles(Canvas canvas, Size size, double t, Offset p) {
    final paint = Paint()..maskFilter = const MaskFilter.blur(BlurStyle.normal, 3);
    for (final pt in scene.particles) {
      final y = ((pt.y - t * pt.speed) % 1.0) * size.height;
      final x = pt.x * size.width +
          sin(t * 0.6 + pt.twinkle) * 12 -
          p.dx * 50 * pt.size / 3;
      final a = (0.4 + 0.6 * (0.5 + 0.5 * sin(t * 2.5 + pt.twinkle))) *
          intensity;
      paint.color = (pt.magenta ? AppColors.magenta : AppColors.cyan)
          .withValues(alpha: a);
      canvas.drawCircle(Offset(x, y - p.dy * 20), pt.size * 1.6, paint);
    }
  }

  @override
  bool shouldRepaint(covariant _BackgroundPainter old) =>
      old.intensity != intensity;
}

/// CRT scanlines + vignette drawn on top of everything. Static, so it's cheap.
class CrtOverlay extends StatelessWidget {
  const CrtOverlay({super.key});

  @override
  Widget build(BuildContext context) {
    return const IgnorePointer(
      child: RepaintBoundary(
        child: CustomPaint(size: Size.infinite, painter: _CrtPainter()),
      ),
    );
  }
}

class _CrtPainter extends CustomPainter {
  const _CrtPainter();

  @override
  void paint(Canvas canvas, Size size) {
    final lines = Paint()..color = Colors.black.withValues(alpha: 0.18);
    for (double y = 0; y < size.height; y += 3) {
      canvas.drawRect(Rect.fromLTWH(0, y, size.width, 1), lines);
    }
    canvas.drawRect(
      Offset.zero & size,
      Paint()
        ..shader = ui.Gradient.radial(
          size.center(Offset.zero),
          size.longestSide * 0.7,
          [Colors.transparent, Colors.black.withValues(alpha: 0.75)],
          [0.55, 1],
        ),
    );
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => false;
}

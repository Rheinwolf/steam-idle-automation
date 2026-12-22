// The living background: night-blue aurora, twinkling stars and a 3D grid
// floor that glides towards the viewer (drawn in perspective).

import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

import 'theme.dart';

class LivingBackground extends StatefulWidget {
  const LivingBackground({super.key, this.energy = 0, this.child});

  /// 0 = calm, 1 = installing (faster grid, brighter aurora).
  final double energy;
  final Widget? child;

  @override
  State<LivingBackground> createState() => _LivingBackgroundState();
}

class _LivingBackgroundState extends State<LivingBackground> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(vsync: this, duration: const Duration(seconds: 60))..repeat();
  late final List<_Star> _stars;

  @override
  void initState() {
    super.initState();
    final r = math.Random(7);
    _stars = List.generate(
      140,
      (_) => _Star(
        r.nextDouble(),
        r.nextDouble() * 0.62,
        0.4 + r.nextDouble() * 1.4,
        r.nextDouble() * math.pi * 2,
        0.4 + r.nextDouble() * 1.6,
      ),
    );
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return TweenAnimationBuilder<double>(
      tween: Tween(end: widget.energy),
      duration: const Duration(milliseconds: 1200),
      curve: Curves.easeInOut,
      builder: (context, energy, child) => AnimatedBuilder(
        animation: _c,
        builder: (context, child) =>
            CustomPaint(painter: _BackgroundPainter(_c.value * 60, energy, _stars), child: child),
        child: child,
      ),
      child: widget.child,
    );
  }
}

class _Star {
  _Star(this.x, this.y, this.size, this.phase, this.speed);
  final double x, y, size, phase, speed;
}

class _BackgroundPainter extends CustomPainter {
  _BackgroundPainter(this.t, this.energy, this.stars);

  final double t; // seconds
  final double energy;
  final List<_Star> stars;

  @override
  void paint(Canvas canvas, Size size) {
    final rect = Offset.zero & size;
    canvas.drawRect(
      rect,
      Paint()
        ..shader = const LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [Color(0xFF060A12), Color(0xFF0B1424), Color(0xFF0A0F1C)],
          stops: [0, 0.6, 1],
        ).createShader(rect),
    );

    // Aurora: big soft blobs wandering on slow Lissajous paths.
    final blobs = <(Color, double, double, double, double)>[
      (Sia.cyan, 0.23, 0.17, 0.11, 0.42),
      (Sia.violet, 0.71, 0.13, 0.07, 0.38),
      (Sia.blue, 0.52, 0.31, 0.05, 0.46),
    ];
    for (var i = 0; i < blobs.length; i++) {
      final (color, bx, by, sp, r) = blobs[i];
      final cx = size.width * (bx + 0.12 * math.sin(t * sp + i * 2.1));
      final cy = size.height * (by + 0.08 * math.cos(t * sp * 1.3 + i));
      final radius = size.shortestSide * r;
      _drawRadial(
        canvas,
        Rect.fromCircle(center: Offset(cx, cy), radius: radius),
        [color.withValues(alpha: 0.20 + 0.10 * energy), color.withValues(alpha: 0)],
        const [0, 1],
        radius,
      );
    }

    // Stars, twinkling.
    final star = Paint();
    for (final s in stars) {
      final a = 0.25 + 0.75 * (0.5 + 0.5 * math.sin(t * s.speed + s.phase));
      star.color = Colors.white.withValues(alpha: a * 0.7);
      canvas.drawCircle(Offset(s.x * size.width, s.y * size.height), s.size * 0.6, star);
    }

    // 3D grid floor: a horizon line, rows that scroll towards the viewer.
    final horizon = size.height * 0.64;
    final floor = Rect.fromLTRB(0, horizon, size.width, size.height);
    canvas.save();
    canvas.clipRect(floor);
    canvas.drawRect(
      floor,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [
            Sia.cyan.withValues(alpha: 0.10 + 0.08 * energy),
            Colors.transparent,
          ],
        ).createShader(floor),
    );
    final depth = size.height - horizon;
    final scroll = (t * (0.35 + 1.4 * energy)) % 1.0;
    final line = Paint()
      ..strokeWidth = 1
      ..style = PaintingStyle.stroke;
    // horizontal rows: z from far to near, perspective y = horizon + depth / z
    for (var i = 0; i < 18; i++) {
      final z = 1 + (i - scroll) * 0.9;
      if (z <= 0.2) continue;
      final y = horizon + depth * 1.6 / (z + 0.6);
      if (y > size.height) continue;
      final fade = ((y - horizon) / depth).clamp(0.0, 1.0);
      line.color = Sia.cyan.withValues(alpha: 0.08 + 0.32 * fade);
      canvas.drawLine(Offset(0, y), Offset(size.width, y), line);
    }
    // vertical rays from the vanishing point
    final vx = size.width / 2;
    for (var i = -14; i <= 14; i++) {
      final x = vx + i * size.width / 9;
      line.color = Sia.violet.withValues(alpha: 0.10 + 0.08 * energy);
      canvas.drawLine(Offset(vx + i * 6.0, horizon), Offset(x, size.height), line);
    }
    canvas.restore();
    // glowing horizon
    canvas.drawRect(
      Rect.fromLTRB(0, horizon - 1, size.width, horizon + 1),
      Paint()..color = Sia.cyan.withValues(alpha: 0.35 + 0.25 * energy),
    );
    canvas.drawRect(
      Rect.fromLTRB(0, horizon - 40, size.width, horizon + 40),
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [Colors.transparent, Sia.cyan.withValues(alpha: 0.08), Colors.transparent],
        ).createShader(Rect.fromLTRB(0, horizon - 40, size.width, horizon + 40)),
    );

    // vignette
    _drawRadial(canvas, rect, [
      Colors.transparent,
      Colors.black.withValues(alpha: 0.55),
    ], const [0.55, 1], size.shortestSide);
  }

  /// Fills [area] with a round gradient around its middle. It is drawn small and
  /// scaled up: some Linux graphics drivers calculate the distance with 16 bits,
  /// which overflows at 256 pixels and left a hard circle in the picture (v4.0.3).
  void _drawRadial(Canvas canvas, Rect area, List<Color> colors, List<double> stops, double radius) {
    const scale = 16.0;
    canvas.save();
    canvas.translate(area.center.dx, area.center.dy);
    canvas.scale(scale);
    final small = Rect.fromCenter(center: Offset.zero, width: area.width / scale, height: area.height / scale);
    canvas.drawRect(
      small,
      Paint()
        ..shader = RadialGradient(
          radius: radius / area.shortestSide,
          colors: colors,
          stops: stops,
        ).createShader(small),
    );
    canvas.restore();
  }

  @override
  bool shouldRepaint(covariant _BackgroundPainter old) => old.t != t || old.energy != energy;
}

// Buttons, glass panels, 3D tilt cards, progress ring, confetti.

import 'dart:math' as math;
import 'dart:ui' as ui;

import 'package:material_ui/material_ui.dart';

import 'theme.dart';

/// Frosted glass panel with a fine light edge.
class Glass extends StatelessWidget {
  const Glass({super.key, required this.child, this.padding = const EdgeInsets.all(20), this.radius = 20});

  final Widget child;
  final EdgeInsets padding;
  final double radius;

  @override
  Widget build(BuildContext context) {
    return ClipRRect(
      borderRadius: BorderRadius.circular(radius),
      child: BackdropFilter(
        filter: ui.ImageFilter.blur(sigmaX: 18, sigmaY: 18),
        child: Container(
          padding: padding,
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(radius),
            gradient: LinearGradient(
              begin: Alignment.topLeft,
              end: Alignment.bottomRight,
              colors: [Colors.white.withValues(alpha: 0.09), Colors.white.withValues(alpha: 0.03)],
            ),
            border: Border.all(color: Colors.white.withValues(alpha: 0.10)),
          ),
          child: child,
        ),
      ),
    );
  }
}

/// The main button: gradient, glow, a light sweep, lifts on hover, sinks on press.
class GlowButton extends StatefulWidget {
  const GlowButton({super.key, required this.label, this.onPressed, this.icon, this.primary = true});

  final String label;
  final IconData? icon;
  final VoidCallback? onPressed;
  final bool primary;

  @override
  State<GlowButton> createState() => _GlowButtonState();
}

class _GlowButtonState extends State<GlowButton> with SingleTickerProviderStateMixin {
  late final AnimationController _shine = AnimationController(vsync: this, duration: const Duration(milliseconds: 2600))
    ..repeat();
  bool _hover = false, _down = false;

  @override
  void dispose() {
    _shine.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final enabled = widget.onPressed != null;
    final primary = widget.primary;
    final scale = !enabled ? 1.0 : (_down ? 0.96 : (_hover ? 1.04 : 1.0));
    return MouseRegion(
      cursor: enabled ? SystemMouseCursors.click : SystemMouseCursors.basic,
      onEnter: (_) => setState(() => _hover = true),
      onExit: (_) => setState(() => _hover = _down = false),
      child: GestureDetector(
        onTapDown: enabled ? (_) => setState(() => _down = true) : null,
        onTapUp: enabled ? (_) => setState(() => _down = false) : null,
        onTapCancel: () => setState(() => _down = false),
        onTap: widget.onPressed,
        child: AnimatedScale(
          scale: scale,
          duration: const Duration(milliseconds: 160),
          curve: Curves.easeOutBack,
          child: AnimatedOpacity(
            opacity: enabled ? 1 : 0.4,
            duration: const Duration(milliseconds: 200),
            child: AnimatedContainer(
              duration: const Duration(milliseconds: 200),
              padding: const EdgeInsets.symmetric(horizontal: 26, vertical: 13),
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(14),
                gradient: primary
                    ? const LinearGradient(colors: [Sia.cyan, Sia.blue, Sia.violet])
                    : LinearGradient(
                        colors: [
                          Colors.white.withValues(alpha: _hover ? 0.14 : 0.08),
                          Colors.white.withValues(alpha: _hover ? 0.10 : 0.04),
                        ],
                      ),
                border: primary ? null : Border.all(color: Colors.white.withValues(alpha: 0.16)),
                boxShadow: primary && enabled
                    ? [
                        BoxShadow(
                          color: Sia.cyan.withValues(alpha: _hover ? 0.55 : 0.32),
                          blurRadius: _hover ? 28 : 18,
                          offset: const Offset(0, 6),
                        ),
                        BoxShadow(
                          color: Sia.violet.withValues(alpha: 0.25),
                          blurRadius: 30,
                          offset: const Offset(0, 10),
                        ),
                      ]
                    : null,
              ),
              child: Stack(
                children: [
                  if (primary && enabled)
                    Positioned.fill(
                      child: AnimatedBuilder(
                        animation: _shine,
                        builder: (context, _) {
                          final x = -1.5 + 4.0 * _shine.value;
                          return DecoratedBox(
                            decoration: BoxDecoration(
                              gradient: LinearGradient(
                                begin: Alignment(x - 0.5, -1),
                                end: Alignment(x + 0.5, 1),
                                colors: [Colors.transparent, Colors.white.withValues(alpha: 0.35), Colors.transparent],
                              ),
                            ),
                          );
                        },
                      ),
                    ),
                  Row(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Text(
                        widget.label,
                        style: TextStyle(
                          fontSize: 15,
                          fontWeight: FontWeight.w600,
                          color: primary ? Colors.white : Sia.text,
                          letterSpacing: 0.3,
                        ),
                      ),
                      if (widget.icon != null) ...[
                        const SizedBox(width: 10),
                        AnimatedSlide(
                          offset: Offset(_hover ? 0.25 : 0, 0),
                          duration: const Duration(milliseconds: 200),
                          child: Icon(widget.icon, size: 18, color: primary ? Colors.white : Sia.text),
                        ),
                      ],
                    ],
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

/// A card that tilts towards the mouse in 3D, with a light reflex and an
/// animated rainbow edge when it is selected.
class TiltCard extends StatefulWidget {
  const TiltCard({super.key, required this.child, required this.selected, this.onTap, this.accent = Sia.cyan});

  final Widget child;
  final bool selected;
  final VoidCallback? onTap;
  final Color accent;

  @override
  State<TiltCard> createState() => _TiltCardState();
}

class _TiltCardState extends State<TiltCard> with SingleTickerProviderStateMixin {
  Offset _pos = Offset.zero; // -1..1
  bool _hover = false;
  late final AnimationController _spin = AnimationController(vsync: this, duration: const Duration(seconds: 4))
    ..repeat();

  @override
  void dispose() {
    _spin.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, box) {
        return MouseRegion(
          cursor: widget.onTap == null ? MouseCursor.defer : SystemMouseCursors.click,
          onEnter: (_) => setState(() => _hover = true),
          onExit: (_) => setState(() {
            _hover = false;
            _pos = Offset.zero;
          }),
          onHover: (e) => setState(
            () => _pos = Offset(
              (e.localPosition.dx / box.maxWidth) * 2 - 1,
              (e.localPosition.dy / (box.maxHeight.isFinite ? box.maxHeight : 300)) * 2 - 1,
            ),
          ),
          child: GestureDetector(
            onTap: widget.onTap,
            child: TweenAnimationBuilder<Offset>(
              tween: Tween(end: _pos),
              duration: const Duration(milliseconds: 180),
              builder: (context, p, child) => Transform(
                alignment: Alignment.center,
                transform: Matrix4.identity()
                  ..setEntry(3, 2, 0.0012)
                  ..rotateX(-p.dy * 0.16)
                  ..rotateY(p.dx * 0.16)
                  ..scaleByDouble(_hover ? 1.02 : 1.0, _hover ? 1.02 : 1.0, 1.0, 1.0),
                child: AnimatedBuilder(
                  animation: _spin,
                  builder: (context, child) => Container(
                    padding: const EdgeInsets.all(2),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(22),
                      gradient: widget.selected
                          ? SweepGradient(
                              transform: GradientRotation(_spin.value * math.pi * 2),
                              colors: [widget.accent, Sia.violet, Sia.blue, widget.accent],
                            )
                          : LinearGradient(
                              colors: [Colors.white.withValues(alpha: 0.12), Colors.white.withValues(alpha: 0.05)],
                            ),
                      boxShadow: [
                        BoxShadow(
                          color: (widget.selected ? widget.accent : Colors.black).withValues(
                            alpha: widget.selected ? 0.35 : 0.4,
                          ),
                          blurRadius: widget.selected ? 30 : 20,
                          offset: Offset(-p.dx * 10, 12 - p.dy * 6),
                        ),
                      ],
                    ),
                    child: child,
                  ),
                  child: ClipRRect(
                    borderRadius: BorderRadius.circular(20),
                    child: Stack(
                      children: [
                        Positioned.fill(
                          child: DecoratedBox(
                            decoration: BoxDecoration(
                              gradient: LinearGradient(
                                begin: Alignment.topLeft,
                                end: Alignment.bottomRight,
                                colors: widget.selected
                                    ? [const Color(0xFF13253D), const Color(0xFF181433)]
                                    : [const Color(0xFF0F1828), const Color(0xFF0C1220)],
                              ),
                            ),
                          ),
                        ),
                        // light reflex following the mouse
                        Positioned.fill(
                          child: IgnorePointer(
                            child: AnimatedOpacity(
                              opacity: _hover ? 1 : 0,
                              duration: const Duration(milliseconds: 250),
                              child: DecoratedBox(
                                decoration: BoxDecoration(
                                  gradient: RadialGradient(
                                    center: Alignment(p.dx, p.dy),
                                    radius: 0.9,
                                    colors: [Colors.white.withValues(alpha: 0.10), Colors.transparent],
                                  ),
                                ),
                              ),
                            ),
                          ),
                        ),
                        child!,
                      ],
                    ),
                  ),
                ),
              ),
              child: widget.child,
            ),
          ),
        );
      },
    );
  }
}

/// Small pill with an icon (status badges).
class Pill extends StatelessWidget {
  const Pill({super.key, required this.text, required this.color, this.icon});

  final String text;
  final Color color;
  final IconData? icon;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(30),
        color: color.withValues(alpha: 0.14),
        border: Border.all(color: color.withValues(alpha: 0.45)),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (icon != null) ...[Icon(icon, size: 14, color: color), const SizedBox(width: 6)],
          Flexible(
            child: Text(
              text,
              overflow: TextOverflow.ellipsis,
              style: TextStyle(color: color, fontSize: 12.5, fontWeight: FontWeight.w600),
            ),
          ),
        ],
      ),
    );
  }
}

/// The big glowing progress ring of the Installing page.
class ProgressRing extends StatefulWidget {
  const ProgressRing({super.key, required this.value, this.size = 220, this.child});

  /// 0..1, or null for "working" (a running comet).
  final double? value;
  final double size;
  final Widget? child;

  @override
  State<ProgressRing> createState() => _ProgressRingState();
}

class _ProgressRingState extends State<ProgressRing> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(vsync: this, duration: const Duration(seconds: 2))..repeat();

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return TweenAnimationBuilder<double>(
      tween: Tween(end: widget.value ?? 0),
      duration: const Duration(milliseconds: 450),
      curve: Curves.easeOut,
      builder: (context, v, child) => AnimatedBuilder(
        animation: _c,
        builder: (context, child) => CustomPaint(
          size: Size.square(widget.size),
          painter: _RingPainter(widget.value == null ? null : v, _c.value),
          child: SizedBox.square(
            dimension: widget.size,
            child: Center(child: child),
          ),
        ),
        child: child,
      ),
      child: widget.child,
    );
  }
}

class _RingPainter extends CustomPainter {
  _RingPainter(this.value, this.t);

  final double? value;
  final double t;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final r = size.shortestSide / 2 - 14;
    final rect = Rect.fromCircle(center: c, radius: r);
    canvas.drawCircle(
      c,
      r,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 12
        ..color = Colors.white.withValues(alpha: 0.06),
    );
    // tick marks
    final tick = Paint()
      ..color = Colors.white.withValues(alpha: 0.12)
      ..strokeWidth = 1.2;
    for (var i = 0; i < 60; i++) {
      final a = i / 60 * math.pi * 2;
      final o = Offset(math.cos(a), math.sin(a));
      canvas.drawLine(c + o * (r + 12), c + o * (r + (i % 5 == 0 ? 20 : 16)), tick);
    }
    double start, sweep;
    if (value == null) {
      start = t * math.pi * 2 - math.pi / 2;
      sweep = math.pi * 0.6;
    } else {
      start = -math.pi / 2;
      sweep = math.max(0.0001, value!.clamp(0.0, 1.0) * math.pi * 2);
    }
    final shader = SweepGradient(
      startAngle: 0,
      endAngle: math.pi * 2,
      transform: GradientRotation(start),
      colors: const [Sia.cyan, Sia.blue, Sia.violet, Sia.cyan],
      stops: const [0, 0.4, 0.8, 1],
    ).createShader(rect);
    final glow = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 22
      ..strokeCap = StrokeCap.round
      ..shader = shader
      ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 14);
    canvas.drawArc(rect, start, sweep, false, glow..color = Colors.white.withValues(alpha: 0.5));
    canvas.drawArc(
      rect,
      start,
      sweep,
      false,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 12
        ..strokeCap = StrokeCap.round
        ..shader = shader,
    );
    // comet head
    final end = start + sweep;
    final head = c + Offset(math.cos(end), math.sin(end)) * r;
    canvas.drawCircle(
      head,
      9,
      Paint()
        ..color = Colors.white
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 6),
    );
    canvas.drawCircle(head, 4.5, Paint()..color = Colors.white);
  }

  @override
  bool shouldRepaint(covariant _RingPainter old) => old.value != value || old.t != t;
}

/// A tick (or, with [cross], a cross) that draws itself, inside a glowing circle.
class DrawnCheck extends StatelessWidget {
  const DrawnCheck({super.key, this.size = 120, this.color = Sia.green, this.cross = false});

  final double size;
  final Color color;
  final bool cross;

  @override
  Widget build(BuildContext context) {
    return TweenAnimationBuilder<double>(
      tween: Tween(begin: 0, end: 1),
      duration: const Duration(milliseconds: 1100),
      curve: Curves.easeOutCubic,
      builder: (context, v, _) => CustomPaint(size: Size.square(size), painter: _CheckPainter(v, color, cross)),
    );
  }
}

class _CheckPainter extends CustomPainter {
  _CheckPainter(this.v, this.color, this.cross);

  final double v;
  final Color color;
  final bool cross;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final r = size.width / 2 - 6;
    final circle = (v / 0.55).clamp(0.0, 1.0);
    final stroke = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 6
      ..strokeCap = StrokeCap.round
      ..color = color;
    canvas.drawCircle(
      c,
      r * (0.9 + 0.1 * circle),
      Paint()
        ..color = color.withValues(alpha: 0.18 * circle)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 18),
    );
    canvas.drawArc(Rect.fromCircle(center: c, radius: r), -math.pi / 2, circle * math.pi * 2, false, stroke);
    final tick = ((v - 0.5) / 0.5).clamp(0.0, 1.0);
    if (tick <= 0) return;
    if (cross) {
      final a = r * 0.36;
      canvas.drawLine(c + Offset(-a, -a), c + Offset(-a, -a) + Offset(2 * a, 2 * a) * (tick * 2).clamp(0.0, 1.0), stroke..strokeWidth = 8);
      if (tick > 0.5) {
        canvas.drawLine(c + Offset(a, -a), c + Offset(a, -a) + Offset(-2 * a, 2 * a) * (tick * 2 - 1), stroke);
      }
      return;
    }
    final p1 = c + Offset(-r * 0.42, r * 0.02);
    final p2 = c + Offset(-r * 0.1, r * 0.34);
    final p3 = c + Offset(r * 0.45, -r * 0.3);
    final path = Path()..moveTo(p1.dx, p1.dy);
    final l1 = (p2 - p1).distance, l2 = (p3 - p2).distance;
    final len = (l1 + l2) * tick;
    if (len <= l1) {
      final q = Offset.lerp(p1, p2, len / l1)!;
      path.lineTo(q.dx, q.dy);
    } else {
      path.lineTo(p2.dx, p2.dy);
      final q = Offset.lerp(p2, p3, (len - l1) / l2)!;
      path.lineTo(q.dx, q.dy);
    }
    canvas.drawPath(path, stroke..strokeWidth = 8);
  }

  @override
  bool shouldRepaint(covariant _CheckPainter old) => old.v != v;
}

/// A burst of confetti in the Setup's colours (plays once).
class Confetti extends StatefulWidget {
  const Confetti({super.key});

  @override
  State<Confetti> createState() => _ConfettiState();
}

class _ConfettiState extends State<Confetti> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(vsync: this, duration: const Duration(milliseconds: 3200))
    ..forward();
  final _bits = List.generate(110, (i) {
    final r = math.Random(i * 31 + 5);
    return (
      r.nextDouble() * math.pi * 2, // direction
      280 + r.nextDouble() * 420, // speed px/s
      r.nextDouble() * 10 - 5, // spin
      [Sia.cyan, Sia.violet, Sia.green, Sia.amber, Colors.white][i % 5],
      4 + r.nextDouble() * 6,
    );
  });

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return IgnorePointer(
      child: AnimatedBuilder(
        animation: _c,
        builder: (context, _) => CustomPaint(painter: _ConfettiPainter(_c.value * 3.2, _bits), size: Size.infinite),
      ),
    );
  }
}

class _ConfettiPainter extends CustomPainter {
  _ConfettiPainter(this.t, this.bits);

  final double t;
  final List<(double, double, double, Color, double)> bits;

  @override
  void paint(Canvas canvas, Size size) {
    final origin = Offset(size.width / 2, size.height * 0.38);
    for (final (dir, speed, spin, color, s) in bits) {
      final drag = (1 - math.exp(-t * 1.6)) / 1.6;
      final p = origin + Offset(math.cos(dir), math.sin(dir) - 0.35) * speed * drag + Offset(0, 140 * t * t);
      final alpha = (1 - t / 3.2).clamp(0.0, 1.0);
      canvas.save();
      canvas.translate(p.dx, p.dy);
      canvas.rotate(spin * t);
      canvas.drawRRect(
        RRect.fromRectAndRadius(
          Rect.fromCenter(center: Offset.zero, width: s, height: s * 0.5),
          const Radius.circular(1),
        ),
        Paint()..color = color.withValues(alpha: alpha),
      );
      canvas.restore();
    }
  }

  @override
  bool shouldRepaint(covariant _ConfettiPainter old) => old.t != t;
}

// A real 3D logo: the app icon as a thick glowing coin that turns in space,
// with a ring of light particles orbiting it (depth-sorted, in perspective).

import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

import 'theme.dart';

class Logo3D extends StatefulWidget {
  const Logo3D({super.key, this.size = 180, this.spin = 1.0});

  final double size;

  /// Turning speed (1 = one turn in about 7 seconds).
  final double spin;

  @override
  State<Logo3D> createState() => _Logo3DState();
}

class _Logo3DState extends State<Logo3D> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(vsync: this, duration: const Duration(seconds: 70))..repeat();

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final s = widget.size;
    return SizedBox(
      width: s * 1.9,
      height: s * 1.55,
      child: AnimatedBuilder(
        animation: _c,
        builder: (context, _) {
          final t = _c.value * 70; // seconds
          final angle = t * 0.9 * widget.spin;
          final tilt = 0.18 * math.sin(t * 0.7);
          final bob = 6 * math.sin(t * 1.3);
          final particles = List.generate(28, (i) {
            final a = i / 28 * math.pi * 2 + t * 0.6;
            final r = s * (0.78 + 0.05 * math.sin(i * 1.7 + t));
            // orbit tilted 70° towards the viewer
            final x = math.cos(a) * r;
            final z = math.sin(a) * r;
            final y = z * 0.28 + 4 * math.sin(i + t * 2);
            return (x, y, z, i);
          })..sort((p, q) => p.$3.compareTo(q.$3));
          Widget particle((double, double, double, int) p) {
            final depth = (p.$3 / (s * 0.85) + 1) / 2; // 0 back .. 1 front
            final d = 3 + 5 * depth;
            final color = Color.lerp(Sia.violet, Sia.cyan, (p.$4 % 5) / 4)!;
            return Transform.translate(
              offset: Offset(p.$1, p.$2 + bob),
              child: Container(
                width: d,
                height: d,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: color.withValues(alpha: 0.35 + 0.65 * depth),
                  boxShadow: [BoxShadow(color: color.withValues(alpha: 0.8 * depth), blurRadius: 10)],
                ),
              ),
            );
          }

          final back = particles.where((p) => p.$3 < 0).map(particle);
          final front = particles.where((p) => p.$3 >= 0).map(particle);
          return Stack(
            alignment: Alignment.center,
            children: [
              // floor reflection / shadow
              Transform.translate(
                offset: Offset(0, s * 0.68),
                child: Container(
                  width: s * (1.0 + 0.1 * math.cos(angle * 2)),
                  height: s * 0.16,
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(s),
                    gradient: RadialGradient(colors: [Sia.cyan.withValues(alpha: 0.35), Colors.transparent]),
                  ),
                ),
              ),
              ...back,
              Transform.translate(offset: Offset(0, bob), child: _coin(s, angle, tilt)),
              ...front,
            ],
          );
        },
      ),
    );
  }

  Widget _coin(double s, double angle, double tilt) {
    const layers = 14;
    final thickness = s * 0.12;
    final facingFront = math.cos(angle) >= 0;
    final children = <Widget>[];
    // halo
    children.add(
      Container(
        width: s * 1.25,
        height: s * 1.25,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          boxShadow: [
            BoxShadow(color: Sia.cyan.withValues(alpha: 0.30), blurRadius: s * 0.45, spreadRadius: s * 0.02),
            BoxShadow(color: Sia.violet.withValues(alpha: 0.25), blurRadius: s * 0.7),
          ],
        ),
      ),
    );
    Matrix4 m(double z) => Matrix4.identity()
      ..setEntry(3, 2, 0.0016)
      ..rotateX(tilt)
      ..rotateY(angle)
      ..translateByDouble(0.0, 0.0, z, 1.0);
    // the coin edge: stacked discs from back to front (in the direction we look)
    final order = List.generate(layers, (i) => i);
    if (!facingFront) order.setAll(0, order.reversed.toList());
    for (final i in order) {
      final z = -thickness / 2 + thickness * i / (layers - 1);
      final shade = 0.55 + 0.45 * (i / (layers - 1));
      children.add(
        Transform(
          alignment: Alignment.center,
          transform: m(z),
          child: Container(
            width: s,
            height: s,
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              gradient: SweepGradient(
                transform: GradientRotation(angle),
                colors: [
                  Color.lerp(const Color(0xFF0E2238), Sia.cyan, 0.55 * shade)!,
                  Color.lerp(const Color(0xFF120E2E), Sia.violet, 0.6 * shade)!,
                  Color.lerp(const Color(0xFF0E2238), Sia.cyan, 0.55 * shade)!,
                ],
              ),
            ),
          ),
        ),
      );
    }
    // the face that points at us
    final faceZ = facingFront ? thickness / 2 + 0.5 : -thickness / 2 - 0.5;
    children.add(
      Transform(
        alignment: Alignment.center,
        transform: m(faceZ),
        child: Transform(
          alignment: Alignment.center,
          transform: Matrix4.identity()..rotateY(facingFront ? 0 : math.pi),
          child: Container(
            width: s,
            height: s,
            padding: EdgeInsets.all(s * 0.1),
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              gradient: const RadialGradient(
                center: Alignment(-0.35, -0.4),
                colors: [Color(0xFF233A5A), Color(0xFF0B1322)],
              ),
              border: Border.all(color: Sia.cyan.withValues(alpha: 0.9), width: s * 0.025),
            ),
            child: Stack(
              fit: StackFit.expand,
              children: [
                Image.asset('assets/icon.png', filterQuality: FilterQuality.high),
                // moving gloss
                ClipOval(
                  child: DecoratedBox(
                    decoration: BoxDecoration(
                      gradient: LinearGradient(
                        begin: Alignment(-1 + 2 * ((angle / math.pi) % 1), -1),
                        end: Alignment(1 + 2 * ((angle / math.pi) % 1), 1),
                        colors: [Colors.transparent, Colors.white.withValues(alpha: 0.22), Colors.transparent],
                        stops: const [0.35, 0.5, 0.65],
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
    return Stack(alignment: Alignment.center, children: children);
  }
}

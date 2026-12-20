import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/eta.dart';

const double h = 3600.0;
final _cases = '..${Platform.pathSeparator}tests${Platform.pathSeparator}fixtures${Platform.pathSeparator}shared'
    '${Platform.pathSeparator}total_eta_cases.json';

ModeLoad? _ml(dynamic d) {
  if (d == null) return null;
  final m = d as Map<String, dynamic>;
  List<double> l(String k) => [for (final x in m[k] as List) (x as num).toDouble()];
  return ModeLoad(
    running: l('running'),
    pending: l('pending'),
    slots: m['slots'] as int,
    perNew: (m['per_new'] as num).toDouble(),
    share: (m['share'] as num).toDouble(),
  );
}

void main() {
  group('Total ETA: same results as the Python app (shared cases)', () {
    final data = jsonDecode(File(_cases).readAsStringSync()) as Map<String, dynamic>;
    for (final c in (data['cases'] as List).cast<Map<String, dynamic>>()) {
      test(c['name'], () {
        final f = c['free'] as Map<String, dynamic>?;
        final free = f == null
            ? null
            : FreeLoad(claims: (f['claims'] as num).toDouble(), work: (f['work'] as num).toDouble());
        final sim = EtaEngine.simulateTotal(free, _ml(c['ach']), _ml(c['pt']), pool: c['pool'] as int);
        (c['expected_end'] as Map<String, dynamic>).forEach((k, v) {
          expect(sim.end[k], closeTo((v as num).toDouble(), 0.01), reason: k);
        });
        expect(sim.newAch, closeTo((c['expected_new_ach'] as num).toDouble(), 0.01));
        expect(sim.newPt, closeTo((c['expected_new_pt'] as num).toDouble(), 0.01));
      });
    }
  });

  group('Total ETA', () {
    EtaEngine engine() => EtaEngine()..nowSeconds = () => 1000000.0;

    test('is the slowest stage, not the sum', () {
      final est = engine().estimateTotal(
          null, ModeLoad(pending: [60, 60, 60, 60], slots: 2), ModeLoad(pending: List.filled(10, h), slots: 5));
      expect(est.workSeconds, closeTo(2 * h, 1));
      expect(est.bottleneck, 'playtime');
      expect(est.modes, ['achievements', 'playtime']);
    });

    test('claimed games are unlocked first, then idled', () {
      final sim = EtaEngine.simulateTotal(const FreeLoad(claims: 10, work: 10 * h),
          ModeLoad(slots: 1, perNew: h), ModeLoad(slots: 32, perNew: 2 * h));
      expect(sim.end['free'], closeTo(10 * h, 1));
      expect(sim.end['achievements'], closeTo(11 * h, 1));
      expect(sim.end['playtime'], closeTo(13 * h, 1));
    });

    test('endless Playtime keeps the other stages', () {
      final est = engine()
          .estimateTotal(const FreeLoad(claims: 30, work: 2 * h), null, ModeLoad(pending: [h], endless: true));
      expect(est.endless, isTrue);
      expect(est.stageEnd.containsKey('playtime'), isFalse);
      expect(est.stageEnd['free'], closeTo(2 * h, 1));
    });

    test('nothing planned', () {
      expect(engine().estimateTotal(null, null, null).done, isTrue);
    });

    test('huge backlog stays fast and plausible', () {
      final sw = Stopwatch()..start();
      final est = engine().estimateTotal(
          const FreeLoad(claims: 150000, work: 150000 / 18 * h, workLow: 150000 / 20 * h, workHigh: 150000 / 15 * h),
          ModeLoad(pending: List.filled(3000, 60.0), slots: 3, perNew: 40, share: 0.4),
          ModeLoad(running: List.filled(29, 5 * h), pending: List.filled(800, 26 * h), slots: 29, perNew: 26 * h));
      expect(sw.elapsedMilliseconds, lessThan(3000));
      expect(est.workSeconds / ((800 + 150000) * 26 * h / 29), closeTo(1.0, 0.02));
      expect(est.details, contains('Engpass'));
    });

    test('free card estimate feeds the total', () {
      final e = engine();
      final free = EtaEngine.freeLoadOf(e.estimateFreePackages(500));
      expect(free, isNotNull);
      expect(free!.workLow!, lessThan(free.work));
      expect(free.workHigh!, greaterThan(free.work));
    });
  });
}

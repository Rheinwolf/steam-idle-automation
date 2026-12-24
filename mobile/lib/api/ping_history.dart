import 'reach.dart';

/// Best, average and slowest of one direction.
class PingStats {
  const PingStats([this.count = 0, this.best, this.mean, this.slowest]);
  final int count;
  final double? best, mean, slowest;

  factory PingStats.fromJson(Object? j) {
    double? n(String key) => j is Map && j[key] is num ? (j[key] as num).toDouble() : null;
    return PingStats(n('count')?.toInt() ?? 0, n('best'), n('mean'), n('slowest'));
  }
}

/// One measurement as the PC wrote it down.
class PingEntry {
  const PingEntry(this.at, this.ms, {this.down = false, this.reach, this.name = ''});
  final DateTime at;
  final double ms;

  /// Timed by the PC (PC → phone → PC), otherwise by the phone.
  final bool down;
  final Reach? reach;
  final String name;
}

/// The history the PC keeps (`GET /api/v1/pings`, PC v4.7.2+). Same rules as `PingHistory.swift`.
class PingHistory {
  const PingHistory({this.keep = true, this.total = 0, this.up = const PingStats(), this.down = const PingStats(), this.entries = const []});

  /// Off: the PC writes nothing new down.
  final bool keep;

  /// All measurements of the period, also those not in [entries].
  final int total;
  final PingStats up, down;

  /// The newest ones, oldest first.
  final List<PingEntry> entries;

  factory PingHistory.fromJson(Map<String, dynamic> j) => PingHistory(
        keep: j['keep'] != false,
        total: j['total'] is num ? (j['total'] as num).toInt() : 0,
        up: PingStats.fromJson(j['up']),
        down: PingStats.fromJson(j['down']),
        entries: [
          for (final e in j['pings'] is List ? j['pings'] as List : const <Object?>[])
            if (e is Map && e['t'] is num && e['ms'] is num)
              PingEntry(DateTime.fromMillisecondsSinceEpoch((e['t'] as num).toInt()), (e['ms'] as num).toDouble(),
                  down: e['dir'] == 'down', reach: Reach.values.asNameMap()['${e['way']}'], name: '${e['name'] ?? ''}'),
        ],
      );

  List<PingEntry> of({required bool down}) => [for (final e in entries) if (e.down == down) e];

  /// Start of a period (`day`, `week`, `all`) in milliseconds, 0 = everything.
  static int since(String period, DateTime now) {
    final days = const {'day': 1, 'week': 7}[period];
    return days == null ? 0 : now.millisecondsSinceEpoch - days * 86400000;
  }
}

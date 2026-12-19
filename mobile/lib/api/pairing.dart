import 'package:steam_idle_preview/core/remote_server.dart' show RemoteToken;

/// What the phone needs to reach a PC: address, port and pairing code.
class PairTarget {
  const PairTarget(this.host, this.port, this.token);
  final String host, token;
  final int port;

  @override
  bool operator ==(Object other) => other is PairTarget && other.host == host && other.port == port && other.token == token;
  @override
  int get hashCode => Object.hash(host, port, token);
  @override
  String toString() => 'PairTarget($host, $port, $token)';
}

class Pairing {
  static const defaultPort = 8765;
  static const _alphabet = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';

  /// Upper case, letters and digits only – exactly the PC's rule (shared code from the desktop app).
  static String normalizeCode(String raw) => RemoteToken.normalize(raw);

  static bool isPlausibleCode(String code) => code.length == 8 && code.split('').every(_alphabet.contains);

  /// Reads the QR code / link of the PC: `http://<ip>:<port>/?t=<CODE>`.
  /// Also accepts `host:port` or a bare host (then [code] must be given separately).
  static PairTarget? parse(String text, [String code = '']) {
    final raw = text.trim();
    if (raw.isEmpty) return null;
    final uri = Uri.tryParse(raw.contains('://') ? raw : 'http://$raw');
    if (uri == null || (uri.scheme != 'http' && uri.scheme != 'https') || uri.host.isEmpty) return null;
    final port = uri.hasPort && uri.port > 0 && uri.port <= 65535 ? uri.port : defaultPort;
    final token = normalizeCode(uri.queryParameters['t'] ?? code);
    if (token.isEmpty) return null;
    return PairTarget(uri.host, port, token);
  }
}

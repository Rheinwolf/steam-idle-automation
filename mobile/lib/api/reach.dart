import '../l10n/l10n.dart';

/// How the phone reaches the PC (v4.6.7), shown under its name. Same rules as `Reach.swift` of the iPhone app.
enum Reach {
  home,
  tailscale,
  cloudflare,
  direct;

  /// [far] = through the mailbox at Cloudflare; otherwise the address of the PC tells the way.
  static Reach of(String host, {required bool far}) {
    if (far) return cloudflare;
    final h = host.toLowerCase().replaceAll(RegExp(r'^[\[.]+|[\].]+$'), '');
    if (h.contains(':')) {
      if (h.startsWith('fd7a:115c:a1e0:')) return tailscale;
      return RegExp('^(fc|fd|fe[89ab])').hasMatch(h) ? home : direct;
    }
    final parts = h.split('.');
    final n = [for (final p in parts) if (RegExp(r'^\d{1,3}$').hasMatch(p) && int.parse(p) < 256) int.parse(p)];
    if (parts.length == 4 && n.length == 4) {
      return switch ((n[0], n[1])) {
        (100, >= 64 && <= 127) => tailscale,
        (10, _) || (172, >= 16 && <= 31) || (192, 168) || (169, 254) => home,
        _ => direct,
      };
    }
    if (h.endsWith('.ts.net')) return tailscale;
    const local = ['.local', '.lan', '.home', '.internal', '.home.arpa', '.fritz.box'];
    return parts.length == 1 || local.any(h.endsWith) ? home : direct;
  }
}

String reachText(Reach r) => switch (r) {
      Reach.home => t('via_home'),
      Reach.tailscale => 'Tailscale',
      Reach.cloudflare => 'Cloudflare',
      Reach.direct => t('via_direct'),
    };

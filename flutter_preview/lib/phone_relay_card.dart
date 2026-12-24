import 'dart:async';

import 'package:flutter/material.dart';

import 'core/remote_relay.dart';
import 'core/relay_setup.dart';
import 'core/remote_server.dart';
import 'theme.dart';

/// v4.5.9, the road part of the phone remote's settings card: the letter box in the user's own Cloudflare account, a test, what the phone
/// may do on the road, and a check of the other way (Tailscale).
class PhoneRelayCard extends StatefulWidget {
  const PhoneRelayCard({
    super.key,
    required this.palette,
    required this.relay,
    required this.confirm,
    required this.openUrl,
  });

  final AppPalette palette;
  final RemoteRelay relay;
  final Future<bool> Function(String message) confirm;
  final void Function(String url) openUrl;

  @override
  State<PhoneRelayCard> createState() => _PhoneRelayCardState();
}

class _PhoneRelayCardState extends State<PhoneRelayCard> {
  final TextEditingController _token = TextEditingController(); // never stored

  RemoteRelay get relay => widget.relay;

  @override
  void dispose() {
    _token.dispose();
    super.dispose();
  }

  void _setUp() {
    final token = _token.text;
    _token.clear();
    relay.setUp(token);
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(listenable: relay, builder: (_, _) => _content());

  Widget _content() {
    final p = widget.palette, ready = relay.isSetUp, busy = relay.settingUp, on = relay.on('remote_relay');
    final text = TextStyle(color: p.text, fontSize: 12.5), small = TextStyle(color: p.muted, fontSize: 11.5);
    final state = relay.state;

    Widget option(String key, String label, bool usable) => Row(children: [
          Checkbox(
              key: ValueKey(key), value: relay.on(key), onChanged: usable ? (v) => relay.patch({key: v ?? false}) : null),
          Flexible(child: Text(rlT(label), style: usable ? text : small)),
        ]);
    Widget button(String key, String label, VoidCallback? press, {bool main = false}) {
      final child = Text(rlT(label), style: const TextStyle(fontSize: 12));
      return main
          ? FilledButton(key: ValueKey(key), onPressed: press, child: child)
          : OutlinedButton(key: ValueKey(key), onPressed: press, child: child);
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(rlT('rl_part_road'), style: text.copyWith(fontSize: 14, fontWeight: FontWeight.w800)),
      const SizedBox(height: 4),
      Text(rlT('rl_hint'), style: small),
      option('remote_relay', 'rl_enable', ready),
      Text(relay.line(),
          key: const ValueKey('relay_state'),
          style: TextStyle(color: state == 'error' ? p.danger : p.text, fontSize: 12.5, fontWeight: FontWeight.w600)),
      if (ready) SelectableText('${rlT('rl_url')}: ${relay.text('remote_relay_url')}', style: small),
      const SizedBox(height: 8),
      if (busy || relay.needsSetup) ...[
        Text(rlT('rl_steps'), style: text.copyWith(height: 1.4)),
        const SizedBox(height: 8),
        Wrap(spacing: 8, runSpacing: 6, children: [
          button('relay_signup', 'rl_signup', () => widget.openUrl(kCloudflareSignUp)),
          button('relay_token_page', 'rl_token_page', () => widget.openUrl(cloudflareTokenUrl())),
        ]),
        const SizedBox(height: 8),
        TextField(
          key: const ValueKey('relay_token'),
          controller: _token,
          obscureText: true,
          enableSuggestions: false,
          autocorrect: false,
          style: text,
          decoration: InputDecoration(isDense: true, labelText: rlT('rl_token')),
          onSubmitted: busy ? null : (_) => _setUp(),
        ),
        const SizedBox(height: 8),
        button('relay_set_up', 'rl_set_up', busy ? null : _setUp, main: true),
        const SizedBox(height: 8),
      ],
      Wrap(spacing: 8, runSpacing: 6, children: [
        button('relay_test', 'rl_test', ready && !busy && !relay.testing ? relay.test : null),
        button('relay_remove', 'rl_remove', ready && !busy
            ? () async {
                if (await widget.confirm(rlT('rl_remove_ask'))) relay.forget();
              }
            : null),
      ]),
      if (relay.said.isNotEmpty)
        Padding(
          padding: const EdgeInsets.only(top: 6),
          child: Text(relay.said, key: const ValueKey('relay_said'), style: text),
        ),
      const SizedBox(height: 6),
      option('remote_relay_actions', 'rl_actions', on),
      option('remote_relay_login', 'rl_login', on),
      option('remote_relay_log', 'rl_log', on),
      const Divider(height: 22),
      Text(rlT('rl_ts_title'), style: text.copyWith(fontWeight: FontWeight.w700)),
      const SizedBox(height: 4),
      Text(rlT('rl_ts_hint'), style: small),
      const SizedBox(height: 8),
      button('relay_tailscale', 'rl_ts_test', relay.checking ? null : relay.checkTailscale),
      if (relay.tailscale.isNotEmpty)
        Padding(
          padding: const EdgeInsets.only(top: 6),
          child: SelectableText(relay.tailscale, key: const ValueKey('relay_tailscale_said'), style: text),
        ),
    ]);
  }
}

/// Which way phones use right now, looked up again every two seconds.
class RelayWayLine extends StatefulWidget {
  const RelayWayLine({super.key, required this.palette, required this.relay});

  final AppPalette palette;
  final RemoteRelay relay;

  @override
  State<RelayWayLine> createState() => _RelayWayLineState();
}

class _RelayWayLineState extends State<RelayWayLine> {
  late final Timer _look = Timer.periodic(const Duration(seconds: 2), (_) {
    if (mounted) setState(() {});
  });

  @override
  void initState() {
    super.initState();
    _look;
  }

  @override
  void dispose() {
    _look.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Text(widget.relay.wayLine(),
      key: const ValueKey('relay_way'),
      style: TextStyle(color: widget.palette.accent, fontSize: 14, fontWeight: FontWeight.w800));
}

/// The addresses for the QR code. The one in use stays until another one is confirmed.
class PhoneAddressPicker extends StatelessWidget {
  const PhoneAddressPicker({
    super.key,
    required this.palette,
    required this.addresses,
    required this.used,
    required this.label,
    required this.confirm,
    required this.onChosen,
  });

  final AppPalette palette;
  final List<RemoteAddress> addresses;
  final int used;
  final String Function(RemoteAddress address) label;
  final Future<bool> Function(String message) confirm;
  final void Function(String ip) onChosen;

  Future<void> _choose(int i) async {
    if (i == used) return;
    final old = addresses[used].ip, ip = addresses[i].ip;
    if (await confirm(rlT('rl_addr_ask', {'old': old, 'new': ip}))) onChosen(ip);
  }

  @override
  Widget build(BuildContext context) => Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(rlT('rl_addr_title'), style: TextStyle(color: palette.muted, fontSize: 12)),
        for (var i = 0; i < addresses.length; i++)
          InkWell(
            key: ValueKey('phone_address_$i'),
            onTap: () => unawaited(_choose(i)),
            child: Padding(
              padding: const EdgeInsets.symmetric(vertical: 3),
              child: Row(mainAxisSize: MainAxisSize.min, children: [
                Icon(i == used ? Icons.check_circle_rounded : Icons.circle_outlined,
                    size: 15, color: i == used ? palette.accent : palette.muted),
                const SizedBox(width: 6),
                Flexible(
                  child: Text(label(addresses[i]),
                      style: TextStyle(
                          color: i == used ? palette.text : palette.muted,
                          fontSize: 12.5,
                          fontWeight: i == used ? FontWeight.w700 : FontWeight.w400)),
                ),
              ]),
            ),
          ),
        const SizedBox(height: 4),
        Text(rlT('rl_pick_hint'), style: TextStyle(color: palette.muted, fontSize: 11.5)),
      ]);
}

import 'dart:async';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'core/ai_server.dart';
import 'core/config_store.dart';
import 'core/l10n.dart';
import 'core/mcp_core.dart';
import 'core/mcp_setup.dart';
import 'core/remote_server.dart';
import 'theme.dart';

/// AI assistants (MCP), v3.9.9: settings, server and the "Connect Claude" window.
/// Same settings and behaviour as in the Python app.
class AiController extends ChangeNotifier {
  AiController({required RemoteBridge bridge, required String version, required this.log}) {
    server = AiServer(
      bridge: bridge,
      version: version,
      controlAllowed: () => enabled && control,
      blocked: () => blocked,
      maxPage: () => limits['ai_max_page']!,
      language: () => L10n.language,
    );
  }

  final void Function(String text, {bool warn}) log;
  late final AiServer server;

  bool enabled = false;
  bool control = false;
  int port = kAiDefaultPort;
  String key = '';
  List<String> blocked = [];
  Map<String, int> limits = {for (final e in kAiLimits.entries) e.key: e.value.$3};
  bool pluginLink = false;
  String error = '';
  bool _gone = false;

  Future<void> load() async {
    try {
      final c = (await ConfigStore.loadReadOnly()).config;
      if (_gone) return;
      enabled = c.aiEnabled;
      control = c.aiControl;
      port = c.aiPort;
      key = c.aiKey;
      blocked = List.of(c.aiBlockedTools);
      limits = {'ai_max_page': c.aiMaxPage, 'ai_lock_tries': c.aiLockTries, 'ai_lock_seconds': c.aiLockSeconds};
      pluginLink = c.aiPluginLink;
      if (enabled) await _start();
      _changed();
    } catch (e) {
      log(tr('Das hat nicht geklappt: {0}', ['$e']), warn: true);
    }
  }

  void _changed() {
    if (!_gone) notifyListeners();
  }

  Future<void> _start() async {
    if (key.isEmpty) {
      key = generateAiKey();
      await ConfigStore.savePatch({'ai_key': key});
    }
    _pushLimits();
    try {
      await server.start(port, key);
      if (_gone) return await server.stop();
      error = '';
      log(tr('KI-Assistenten: MCP-Schnittstelle aktiv auf {0} (nur dieser PC).', [aiEndpoint(port)]));
      await _syncLink();
    } on SocketException catch (e) {
      error = tr('Port {0} ist belegt (läuft die andere Steam-Idle-App mit Fernbedienung?).', [port]);
      log('$error (${e.message})', warn: true);
    }
  }

  Future<void> stop() => server.stop();

  void _pushLimits() {
    server
      ..maxFailures = limits['ai_lock_tries']!
      ..lockoutSeconds = limits['ai_lock_seconds']!;
  }

  /// Keeps the file in which the Claude extension finds port and key in step with the settings.
  Future<void> _syncLink() async {
    if (!(enabled && pluginLink && key.isNotEmpty)) return removeAiConnection();
    try {
      await writeAiConnection(port, key);
    } on FileSystemException catch (e) {
      log(tr('Das hat nicht geklappt: {0}', [e.message]), warn: true);
    }
  }

  Future<void> setEnabled(bool on) async {
    enabled = on;
    _changed();
    await ConfigStore.savePatch({'ai_enabled': on});
    if (on) {
      await _start();
    } else {
      await server.stop();
      removeAiConnection();
      error = '';
      log(tr('KI-Assistenten: ausgeschaltet.'));
    }
    _changed();
  }

  Future<void> setControl(bool on) async {
    control = on;
    _changed();
    await ConfigStore.savePatch({'ai_control': on});
    log(on ? tr('KI-Assistenten: Steuern erlaubt.') : tr('KI-Assistenten: nur lesen.'));
  }

  Future<void> setPort(int value) async {
    final v = value.clamp(1024, 65535);
    if (v == port) return _changed();
    port = v;
    await ConfigStore.savePatch({'ai_port': v});
    if (enabled) await _start();
    _changed();
  }

  Future<void> newKey() async {
    key = generateAiKey();
    await ConfigStore.savePatch({'ai_key': key});
    if (enabled) await _start();
    _changed();
  }

  Future<void> setTool(String name, bool allowed) async {
    blocked = cleanBlockedTools(allowed ? blocked.where((n) => n != name) : [...blocked, name])..sort();
    _changed();
    await ConfigStore.savePatch({'ai_blocked_tools': blocked});
  }

  Future<void> setLimit(String name, int value) async {
    final (low, high, _) = kAiLimits[name]!;
    limits[name] = value.clamp(low, high);
    _pushLimits();
    _changed();
    await ConfigStore.savePatch({name: limits[name]});
  }

  Future<void> setPluginLink(bool on) async {
    pluginLink = on;
    _changed();
    await ConfigStore.savePatch({'ai_plugin_link': on});
    await _syncLink();
  }

  @override
  void dispose() {
    _gone = true;
    unawaited(server.stop());
    super.dispose();
  }
}

String _clock(DateTime t) =>
    [t.hour, t.minute, t.second].map((n) => n.toString().padLeft(2, '0')).join(':');

enum AiLamp { off, wait, ok, bad }

/// Colour and text of the three steps. [test]: result of [aiSelfTest], null while it runs.
List<(AiLamp, String)> aiSteps((bool, String)? test, AiServer server, {required bool opened}) {
  final here = server.bridgeSeen;
  final client = server.lastClient;
  return [
    if (test == null)
      (AiLamp.off, '…')
    else if (test.$1)
      (AiLamp.ok, tr('Das Programm antwortet ({0} Werkzeuge, gerade getestet).', [test.$2]))
    else
      (AiLamp.bad, tr('Das Programm antwortet nicht: {0}', [test.$2])),
    if (here != null)
      (AiLamp.ok, '✔ $kExtensionName ${server.lastBridge.split('/').last}')
    else if (opened)
      (AiLamp.wait, tr('Erweiterung übergeben. Jetzt in Claude auf „Installieren“ klicken.'))
    else
      (AiLamp.off, tr('Klick auf den Knopf. Claude öffnet sich und bietet „Installieren“ an – dort bestätigen. Eintippen musst du nichts.')),
    if (here != null)
      (AiLamp.ok, tr('Verbunden: {0}, letzte Anfrage um {1}.', [client.isEmpty ? 'Claude' : client, _clock(here)]))
    else
      (AiLamp.off, tr('Warte auf Claude … (nach dem Installieren die Frage unten stellen)')),
  ];
}

Future<void> _copy(BuildContext context, String text) async {
  await Clipboard.setData(ClipboardData(text: text));
  if (context.mounted) {
    ScaffoldMessenger.maybeOf(context)
        ?.showSnackBar(SnackBar(content: Text(tr('In die Zwischenablage kopiert.')), duration: const Duration(seconds: 2)));
  }
}

/// Opens a file or folder with the program the system has for it (tests replace it).
@visibleForTesting
Future<void> Function(String path) openWithSystem = (path) async {
  final (cmd, args) = Platform.isWindows
      ? ('explorer', [path])
      : Platform.isMacOS
          ? ('open', [path])
          : ('xdg-open', [path]);
  await Process.start(cmd, args, mode: ProcessStartMode.detached);
};

/// The content of the settings card.
class AiPanel extends StatefulWidget {
  const AiPanel({super.key, required this.ai, required this.p, required this.confirm});
  final AiController ai;
  final AppPalette p;
  final Future<bool> Function({required String title, required String message, String okLabel}) confirm;

  @override
  State<AiPanel> createState() => _AiPanelState();
}

class _AiPanelState extends State<AiPanel> {
  bool _showKey = false;
  bool _advanced = false;
  String _test = '';

  AiController get ai => widget.ai;
  AppPalette get p => widget.p;

  Text _muted(String s) => Text(s, style: TextStyle(color: p.muted, fontSize: 12, height: 1.35));

  Widget _switch(String key, String label, bool value, ValueChanged<bool>? onChanged) => Row(children: [
        Switch(key: ValueKey(key), value: value, onChanged: onChanged),
        const SizedBox(width: 6),
        Expanded(child: Text(label, style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700))),
      ]);

  Widget _button(String key, IconData icon, String label, VoidCallback onPressed) => OutlinedButton.icon(
        key: ValueKey(key),
        onPressed: onPressed,
        icon: Icon(icon, size: 15),
        label: Text(label, style: const TextStyle(fontSize: 12)),
      );

  Widget _number(String key, String label, int value, void Function(int v) onDone, {double width = 330}) => SizedBox(
        width: width,
        child: TextFormField(
          key: ValueKey('${key}_$value'),
          initialValue: '$value',
          keyboardType: TextInputType.number,
          inputFormatters: [FilteringTextInputFormatter.digitsOnly],
          style: TextStyle(color: p.text, fontSize: 12.5),
          decoration: InputDecoration(labelText: label, isDense: true),
          onFieldSubmitted: (v) => onDone(int.tryParse(v.trim()) ?? value),
        ),
      );

  Future<void> _toggleControl(bool on) async {
    if (on && !await widget.confirm(title: tr('KI-Assistenten (MCP)'), message: tr('KI-Assistenten erlauben, Spielzeit, Achievements und Free Packages zu starten und zu stoppen?\n\nVor dem Freischalten von Achievements müssen sie dich trotzdem fragen. Du kannst das jederzeit wieder ausschalten.'))) return;
    await ai.setControl(on);
  }

  Future<void> _newKey() async {
    if (await widget.confirm(title: tr('Neuer Schlüssel'), message: tr('Neuen Schlüssel erstellen? KI-Apps, die die Adresse mit dem alten Schlüssel nutzen, gehen erst wieder, wenn du ihnen den neuen gibst.'))) await ai.newKey();
  }

  Future<void> _runTest() async {
    setState(() => _test = '…');
    final (ok, info) = await aiSelfTest(ai.port, ai.key);
    if (mounted) setState(() => _test = ok ? '✔ ${tr('Das Programm antwortet ({0} Werkzeuge, gerade getestet).', [info])}' : '✖ ${tr('Das Programm antwortet nicht: {0}', [info])}');
  }

  void _open(Widget dialog) => unawaited(showDialog<void>(context: context, builder: (_) => dialog));

  @override
  Widget build(BuildContext context) => ListenableBuilder(listenable: ai, builder: (context, _) => _content(context));

  Widget _content(BuildContext context) {
    final running = ai.server.running;
    final seen = ai.server.lastSeen;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      _muted(tr('Lass KI-Apps wie Claude, ChatGPT/Codex, Gemini CLI, Cursor oder LM Studio dieses Programm lesen und – wenn du willst – steuern. Dann fragst du einfach: „Wie weit ist meine Bibliothek?“, „Welche Spiele sind fast fertig?“, „Wie funktioniert Free Packages?“. Das läuft über MCP, den offenen Standard, den all diese Apps verstehen. Verbinden können sich nur Apps auf diesem PC.')),
      const SizedBox(height: 8),
      _switch('ai_enabled_switch', '🤖 ${tr('KI-Assistenten erlauben (Status, Listen, Protokoll und Handbuch lesen)')}', ai.enabled, (v) => unawaited(ai.setEnabled(v))),
      _switch('ai_control_switch', '🎮 ${tr('Steuern erlauben (Modi starten/stoppen, Spiele gleichzeitig, einzelne Spiele)')}', ai.control,
          ai.enabled ? (v) => unawaited(_toggleControl(v)) : null),
      _muted(tr('Aus = nur lesen. Auch mit Steuern muss eine KI dich fragen, bevor sie Achievements freischaltet. Schlüssel, Cookies und der Handy-Code werden nie herausgegeben.')),
      const SizedBox(height: 8),
      _number('ai_port', tr('Port'), ai.port, (v) => unawaited(ai.setPort(v)), width: 120),
      if (ai.enabled) ...[
        const SizedBox(height: 6),
        Text(
          ai.error.isNotEmpty
              ? ai.error
              : (running
                  ? '● ${tr('aktiv')} · ${ai.control ? tr('darf steuern') : tr('nur lesen')}'
                  : tr('● Aus')),
          style: TextStyle(color: running ? p.success : p.danger, fontSize: 12.5, fontWeight: FontWeight.w700),
        ),
      ],
      if (ai.enabled && running) ...[
        const SizedBox(height: 10),
        Wrap(spacing: 8, runSpacing: 8, children: [
          ElevatedButton.icon(
            key: const ValueKey('ai_connect'),
            style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
            onPressed: () => _open(AiConnectDialog(ai: ai, p: p)),
            icon: const Icon(Icons.bolt_rounded, size: 16),
            label: Text(tr('Claude verbinden'), style: const TextStyle(fontSize: 12.5, fontWeight: FontWeight.w800)),
          ),
          _button('ai_other_apps', Icons.extension_rounded, tr('Andere KI-Apps…'), () => _open(_OtherAppsDialog(ai, p))),
        ]),
        const SizedBox(height: 4),
        _muted(tr('Öffnet einen kleinen Assistenten mit drei Lampen: Er zeigt, was als Nächstes zu tun ist, und wird grün, sobald Claude verbunden ist.')),
        const SizedBox(height: 8),
        Wrap(spacing: 8, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
          SelectableText('${tr('Adresse')}: ${aiEndpoint(ai.port)}', style: TextStyle(color: p.text, fontSize: 12.5)),
          _button('ai_copy_url', Icons.copy_rounded, tr('Kopieren'), () => unawaited(_copy(context, aiEndpoint(ai.port)))),
        ]),
        const SizedBox(height: 6),
        Wrap(spacing: 8, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
          Text('${tr('Schlüssel')}: ${_showKey ? ai.key : maskAiKey(ai.key)}',
              style: TextStyle(color: p.text, fontSize: 12.5)),
          _button('ai_show_key', _showKey ? Icons.visibility_off_rounded : Icons.visibility_rounded,
              _showKey ? tr('Verbergen') : tr('Zeigen'), () => setState(() => _showKey = !_showKey)),
          _button('ai_copy_key', Icons.copy_rounded, tr('Kopieren'), () => unawaited(_copy(context, ai.key))),
          _button('ai_new_key', Icons.refresh_rounded, tr('Neuer Schlüssel'), () => unawaited(_newKey())),
        ]),
        const SizedBox(height: 6),
        _muted(seen == null || ai.server.lastClient.isEmpty
            ? '○ ${tr('Noch keine KI-App verbunden.')}'
            : '✔ ${tr('Zuletzt verbunden: {0} ({1})', [ai.server.lastClient, _clock(seen)])}'),
        const SizedBox(height: 4),
        _muted(tr('🔒 Geht nur auf diesem PC (127.0.0.1), braucht diesen Schlüssel, 10 falsche Schlüssel sperren für eine Minute. „Neuer Schlüssel“ trennt jede KI-App, die die Adresse direkt nutzt.')),
        TextButton.icon(
          key: const ValueKey('ai_advanced'),
          onPressed: () => setState(() => _advanced = !_advanced),
          icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
          label: Text(tr('Erweitert'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
        if (_advanced) ..._advancedPart(),
      ],
    ]);
  }

  List<Widget> _advancedPart() {
    final labels = {
      'get_status': tr('Stand lesen'),
      'search_games': tr('Listen durchsuchen'),
      'find_game': tr('Ein Spiel finden'),
      'library_stats': tr('Statistik lesen'),
      'get_log': tr('Protokoll lesen (Geheimes gefiltert)'),
      'get_events': tr('Sehen, was passiert ist'),
      'get_help': tr('Handbuch lesen'),
      'start_mode': tr('Modi starten'),
      'stop_mode': tr('Modi stoppen'),
      'reload_library': tr('Bibliothek neu laden'),
      'set_playtime_slots': tr('Spiele gleichzeitig ändern'),
      'toggle_game': tr('Einzelne Spiele starten/stoppen'),
    };
    final limitLabels = {
      'ai_max_page': tr('Höchstens Einträge je Antwort (empfohlen: {0})', [kAiLimits['ai_max_page']!.$3]),
      'ai_lock_tries': tr('Falsche Schlüssel bis zur Sperre (empfohlen: {0})', [kAiLimits['ai_lock_tries']!.$3]),
      'ai_lock_seconds': tr('Sperrzeit in Sekunden (empfohlen: {0})', [kAiLimits['ai_lock_seconds']!.$3]),
    };
    return [
      Text(tr('Was eine KI nutzen darf'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
      _muted(tr('Haken weg, und keine KI-App sieht es mehr. Alle an = empfohlen.')),
      const SizedBox(height: 6),
      Wrap(spacing: 8, runSpacing: 8, children: [
        for (final name in mcpToolNames)
          FilterChip(
            key: ValueKey('ai_tool_$name'),
            backgroundColor: p.surface,
            selectedColor: p.accent.withValues(alpha: 0.2),
            checkmarkColor: p.accent,
            side: BorderSide(color: blockedColor(name)),
            label: Text('${mcpControlTools.contains(name) ? '🎮' : '👁'} ${labels[name] ?? name}',
                style: TextStyle(color: p.text, fontSize: 12)),
            selected: !ai.blocked.contains(name),
            onSelected: (v) => unawaited(ai.setTool(name, v)),
          ),
      ]),
      const SizedBox(height: 10),
      Wrap(spacing: 12, runSpacing: 8, children: [
        for (final e in limitLabels.entries)
          _number(e.key, e.value, ai.limits[e.key]!, (v) => unawaited(ai.setLimit(e.key, v))),
      ]),
      const SizedBox(height: 8),
      _switch('ai_plugin_link', tr('Claude-Erweiterung/-Plugin findet Adresse und Schlüssel selbst (Datei nur für dein Benutzerkonto)'), ai.pluginLink, (v) => unawaited(ai.setPluginLink(v))),
      const SizedBox(height: 8),
      _button('ai_test', Icons.network_check_rounded, tr('Jetzt testen'), () => unawaited(_runTest())),
      if (_test.isNotEmpty) ...[const SizedBox(height: 4), _muted(_test)],
    ];
  }

  Color blockedColor(String name) => ai.blocked.contains(name) ? p.cardBorder : p.accent;
}

/// Three lamps that show what to do next and turn green once Claude is connected.
class AiConnectDialog extends StatefulWidget {
  const AiConnectDialog({super.key, required this.ai, required this.p});
  final AiController ai;
  final AppPalette p;

  @override
  State<AiConnectDialog> createState() => _AiConnectDialogState();
}

class _AiConnectDialogState extends State<AiConnectDialog> {
  (bool, String)? _test;
  bool _opened = false;
  String _note = '';
  Timer? _timer;

  @override
  void initState() {
    super.initState();
    _timer = Timer.periodic(const Duration(seconds: 1), (_) => setState(() {}));
    unawaited(() async {
      final r = await aiSelfTest(widget.ai.port, widget.ai.key);
      if (mounted) setState(() => _test = r);
    }());
  }

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  /// Puts the extension on disk and lets it find port and key; null when that failed.
  Future<String?> _prepare() async {
    try {
      final file = await exportExtension();
      await widget.ai.setPluginLink(true);
      if (mounted) setState(() => _note = tr('Es öffnet sich nichts? In Claude: Einstellungen → Erweiterungen → Erweiterte Einstellungen → Erweiterung installieren… und diese Datei wählen:\n{0}', [file.path]));
      return file.path;
    } catch (e) {
      if (mounted) setState(() => _note = tr('Das hat nicht geklappt: {0}', ['$e']));
      return null;
    }
  }

  Future<void> _handOver() async {
    final path = await _prepare();
    if (path == null) return;
    try {
      await openWithSystem(path);
      widget.ai.log(tr('KI-Assistenten: Erweiterung für Claude geöffnet ({0}).', [path]));
      if (mounted) setState(() => _opened = true);
    } on ProcessException catch (e) {
      if (mounted) setState(() => _note = '${tr('Das hat nicht geklappt: {0}', [e.message])}\n$_note');
    }
  }

  Future<void> _showFile() async {
    final path = await _prepare();
    if (path == null) return;
    try {
      await openWithSystem(File(path).parent.path);
    } on ProcessException {
      // The path is in the note.
    }
  }

  Future<void> _copyForPlugin(String text) async {
    await _prepare();
    if (mounted) await _copy(context, text);
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.p;
    final steps = aiSteps(_test, widget.ai.server, opened: _opened);
    Color colour(AiLamp l) => switch (l) {
          AiLamp.ok => p.success,
          AiLamp.wait => p.warning,
          AiLamp.bad => p.danger,
          AiLamp.off => p.muted,
        };
    Widget lamp((AiLamp, String) s) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 5),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Container(
              width: 14,
              height: 14,
              margin: const EdgeInsets.only(top: 2),
              decoration: BoxDecoration(color: colour(s.$1), shape: BoxShape.circle),
            ),
            const SizedBox(width: 10),
            Expanded(child: Text(s.$2, style: TextStyle(color: p.text, fontSize: 13, height: 1.35))),
          ]),
        );
    Text muted(String s) => Text(s, style: TextStyle(color: p.muted, fontSize: 12, height: 1.35));
    Widget small(IconData icon, String label, VoidCallback onPressed) => OutlinedButton.icon(
        onPressed: onPressed, icon: Icon(icon, size: 15), label: Text(label, style: const TextStyle(fontSize: 12)));
    return AlertDialog(
      backgroundColor: p.surface,
      title: Text(tr('Claude verbinden'), style: TextStyle(color: p.text)),
      content: SizedBox(
        width: 620,
        child: SingleChildScrollView(
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            muted(tr('Drei Lampen, dann läuft es. Dieses Fenster prüft selbst nach, lass es einfach offen.')),
            const SizedBox(height: 8),
            lamp(steps[0]),
            lamp(steps[1]),
            const SizedBox(height: 4),
            Wrap(spacing: 8, runSpacing: 8, children: [
              ElevatedButton.icon(
                key: const ValueKey('ai_wiz_open'),
                style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
                onPressed: () => unawaited(_handOver()),
                icon: const Icon(Icons.extension_rounded, size: 16),
                label: Text(tr('Erweiterung in Claude öffnen')),
              ),
              small(Icons.folder_open_rounded, tr('Datei zeigen'), () => unawaited(_showFile())),
            ]),
            if (_note.isNotEmpty) ...[const SizedBox(height: 6), SelectableText(_note, style: TextStyle(color: p.muted, fontSize: 12))],
            const SizedBox(height: 4),
            lamp(steps[2]),
            const SizedBox(height: 4),
            Wrap(spacing: 8, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
              Text(tr('Frag Claude jetzt:'), style: TextStyle(color: p.text, fontSize: 12.5)),
              Text('„${tr('Wie weit ist meine Steam-Bibliothek?')}“', style: TextStyle(color: p.accent, fontSize: 12.5)),
              small(Icons.copy_rounded, tr('Kopieren'), () => unawaited(_copy(context, tr('Wie weit ist meine Steam-Bibliothek?')))),
            ]),
            Divider(color: p.cardBorder, height: 24),
            Text(tr('Anderer Weg: als Plugin (Claude Code, Reiter „Code“)'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
            const SizedBox(height: 4),
            muted(tr('In Claude: + → Plugins → Marketplace hinzufügen, {0} einfügen, dann Installieren. Oder im Terminal: {1}', [kMarketplace, kPluginCommand])),
            const SizedBox(height: 6),
            Wrap(spacing: 8, runSpacing: 8, children: [
              small(Icons.copy_rounded, tr('Adresse kopieren'), () => unawaited(_copyForPlugin(kMarketplace))),
              small(Icons.copy_rounded, tr('Befehl kopieren'), () => unawaited(_copyForPlugin(kPluginCommand))),
            ]),
          ]),
        ),
      ),
      actions: [TextButton(onPressed: () => Navigator.of(context).pop(), child: Text(tr('Schließen')))],
    );
  }
}

/// Ready-made texts for the other AI apps: address and key, copy, paste, done.
class _OtherAppsDialog extends StatefulWidget {
  const _OtherAppsDialog(this.ai, this.p);
  final AiController ai;
  final AppPalette p;

  @override
  State<_OtherAppsDialog> createState() => _OtherAppsDialogState();
}

class _OtherAppsDialogState extends State<_OtherAppsDialog> {
  String _client = kAiClients.keys.first;

  @override
  Widget build(BuildContext context) {
    final p = widget.p;
    final text = aiSnippet(_client, widget.ai.port, widget.ai.key);
    final hint = switch (_client) {
      'claude_code' => tr('Diese Zeile einmal in PowerShell oder einem Terminal ausführen. Dann Claude Code starten und zur Kontrolle /mcp eingeben.'),
      'http' => tr('Für Apps, die nur eine URL nehmen: Adresse + Header mit dem Schlüssel. Erreichbar nur für Apps auf diesem PC. Webseiten in der Cloud (chatgpt.com, gemini.google.com) erreichen deinen PC nicht direkt – nimm deren Desktop-/CLI-Apps oder einen der Einträge oben.'),
      _ => tr('In die oben genannte Datei einfügen (gibt es dort schon einen Abschnitt "mcpServers", nur den Teil "steam-idle" ergänzen), speichern, KI-App neu starten.'),
    };
    Text muted(String s) => Text(s, style: TextStyle(color: p.muted, fontSize: 12, height: 1.35));
    return AlertDialog(
      backgroundColor: p.surface,
      title: Text(tr('Andere KI-Apps…'), style: TextStyle(color: p.text)),
      content: SizedBox(
        width: 620,
        child: SingleChildScrollView(
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            muted(tr('Wähle deine KI-App, kopiere den Text und füge ihn dort ein, wo es steht. Lass dieses Programm laufen – die KI redet mit ihm, solange es offen ist.')),
            const SizedBox(height: 8),
            DropdownButton<String>(
              key: const ValueKey('ai_client'),
              value: _client,
              isExpanded: true,
              dropdownColor: p.surface,
              style: TextStyle(color: p.text, fontSize: 13),
              items: [
                for (final e in kAiClients.entries) DropdownMenuItem(value: e.key, child: Text(e.value.$1)),
              ],
              onChanged: (v) => setState(() => _client = v ?? _client),
            ),
            SelectableText(kAiClients[_client]!.$2, style: TextStyle(color: p.accent, fontSize: 12)),
            const SizedBox(height: 8),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(
                  color: p.bg, borderRadius: BorderRadius.circular(8), border: Border.all(color: p.cardBorder)),
              child: SelectableText(text, style: TextStyle(color: p.text, fontFamily: 'Consolas', fontSize: 12)),
            ),
            const SizedBox(height: 8),
            muted(hint),
          ]),
        ),
      ),
      actions: [
        TextButton.icon(
          onPressed: () => unawaited(_copy(context, text)),
          icon: const Icon(Icons.copy_rounded, size: 16),
          label: Text(tr('Kopieren')),
        ),
        TextButton(onPressed: () => Navigator.of(context).pop(), child: Text(tr('Schließen'))),
      ],
    );
  }
}

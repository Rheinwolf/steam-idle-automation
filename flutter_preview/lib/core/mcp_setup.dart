import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/services.dart' show rootBundle;

import 'ai_server.dart';
import 'master_key.dart';

/// AI assistants: connection settings for AI apps, the Claude extension and the
/// connection file the extension reads (v3.9.9, port of `mcp_setup.py`).
///
/// The extension (`steam-idle.mcpb`) and the Claude plugin are the same small Node
/// script. It runs inside Claude, never starts this program and finds port and key in
/// `ai-connection.json`, which exists only while the user has connected Claude.
const String kExtensionName = 'steam-idle.mcpb';
const String kMarketplace = 'Rheinwolf/steam-idle-automation';
const String kPluginCommand = 'claude plugin install steam-idle --marketplace $kMarketplace';
const String kConnectionName = 'ai-connection.json';
const String _serverKey = 'steam-idle';

/// AI apps with a ready-made text, and where it goes. Each one connects by address and key.
const Map<String, (String name, String place)> kAiClients = {
  'claude_code': ('Claude Code (CLI)', 'Terminal / PowerShell'),
  'cursor': ('Cursor', r'%USERPROFILE%\.cursor\mcp.json'),
  'vscode': ('VS Code (Copilot)', r'.vscode\mcp.json  (or: MCP: Add Server…)'),
  'windsurf': ('Windsurf', r'MCP → Open MCP config file  (%APPDATA%\devin\mcp_config.json)'),
  'lm_studio': ('LM Studio', 'LM Studio → Program → Install → Edit mcp.json'),
  'gemini_cli': ('Gemini CLI', r'%USERPROFILE%\.gemini\settings.json'),
  'codex': ('OpenAI Codex CLI', r'%USERPROFILE%\.codex\config.toml'),
  'http': ('Other apps (HTTP URL)', 'URL + header'),
};

/// The text to paste for [client].
String aiSnippet(String client, int port, String key) {
  final url = aiEndpoint(port);
  final headers = {'Authorization': 'Bearer $key'};
  String json(String root, Map<String, dynamic> entry) => const JsonEncoder.withIndent('  ').convert({
        root: {_serverKey: entry}
      });
  return switch (client) {
    'claude_code' =>
      'claude mcp add --scope user --transport http $_serverKey $url --header "Authorization: Bearer $key"',
    'cursor' || 'lm_studio' => json('mcpServers', {'url': url, 'headers': headers}),
    'windsurf' => json('mcpServers', {'serverUrl': url, 'headers': headers}),
    'gemini_cli' => json('mcpServers', {'httpUrl': url, 'headers': headers}),
    'vscode' => json('servers', {'type': 'http', 'url': url, 'headers': headers}),
    'codex' => '[mcp_servers.$_serverKey]\nurl = "$url"\nhttp_headers = { Authorization = "Bearer $key" }',
    _ => json('mcpServers', {'type': 'http', 'url': url, 'headers': headers}),
  };
}

/// Next to `master_key.json`, in the user's own app folder (not in the synced data folder).
File aiConnectionFile() => File('${MasterKey.keyDir()}${Platform.pathSeparator}$kConnectionName');

/// Lets the plugin in: port and key for programs of this Windows/macOS/Linux user.
Future<File> writeAiConnection(int port, String key) async {
  final target = aiConnectionFile();
  await target.parent.create(recursive: true);
  final tmp = File('${target.path}.$pid.tmp');
  try {
    await tmp.create();
    if (!Platform.isWindows) {
      // Before the key goes in: only this user may read it (Windows: the folder already is private).
      final res = await Process.run('chmod', ['600', tmp.path]);
      if (res.exitCode != 0) throw FileSystemException('chmod 600', tmp.path);
    }
    const enc = JsonEncoder.withIndent('  ');
    await tmp.writeAsString(enc.convert({'format': 'sia-ai-connection', 'key': key, 'port': port}), flush: true);
    return await tmp.rename(target.path);
  } catch (_) {
    if (tmp.existsSync()) tmp.deleteSync();
    rethrow;
  }
}

void removeAiConnection() {
  try {
    aiConnectionFile().deleteSync();
  } on FileSystemException {
    // Was not there.
  }
}

/// Puts the extension where the user can open it and returns the file.
Future<File> exportExtension() async {
  final Uint8List raw = Uint8List.sublistView(await rootBundle.load('assets/$kExtensionName'));
  final target = File('${MasterKey.keyDir()}${Platform.pathSeparator}$kExtensionName');
  await target.parent.create(recursive: true);
  await target.writeAsBytes(raw, flush: true);
  return target;
}

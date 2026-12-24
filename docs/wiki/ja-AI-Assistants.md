# AIアシスタント（MCP） 🤖

リストをクリックして回る代わりにAIに聞きましょう：*「ライブラリはどこまで進んだ？」*、*「完了に近いゲーム10本は？」*、*「Free Packagesはなぜ一時停止中？」*、*「価格目標はどう動くの？」*――許可すれば *「プレイ時間を止めて」* も。

本プログラムは **MCP**（Model Context Protocol）を話します。Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio など多くのアプリが理解するオープン標準です。すべてのAIに1つのインターフェース――個別の仕組みは不要です。

MCPは万能コンセントのようなもの：プログラムがコンセントで、どのAIアプリも同じプラグを持ってきます。

> 両方のプログラムで利用可能：Python版は3.5.3以降、Flutter版は3.9.9以降。

## 有効にする（2クリック）

1. *設定 → AIアシスタント（MCP） → AIアシスタントを許可。*
2. **Claude を接続** → **拡張機能を Claude で開く** をクリックし、Claudeで *インストール* を確認。ほかのAIアプリは **その他の AI アプリ…** で選び、表示されたテキストをコピー。
3. ウィンドウには3つのランプがあり、Claudeが接続すると3つ目が緑になります。Claudeに聞きます：*「私の Steam ライブラリはどこまで進んだ？」*

プログラムは起動したままにしてください：AIは起動中のプログラムと話します。閉じていると、AIには「プログラムを起動してください」という明確な返事が返ります。

3.9.9以降、Claudeは専用の小さな拡張機能で接続します。プログラムを起動したりロックしたりしないため、更新の妨げになりません。最新ファイルは毎回のリリースに含まれます（*Claude extension*、`.mcpb`）。

**別の方法：プラグインとして（Claude Code、Code タブ）:** Claude で + → Plugins → Add marketplace を選び、`Rheinwolf/steam-idle-automation` を貼り付けて Install。またはターミナルで：`claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### ステータス行と `/sia-reload`

- **ステータス行**（Claude Code と Claude アプリの *Code* タブ）：入力欄の上に、プログラムの言語で *Steam Idle Automation 読み込み済み・実行中* と小さな概要が表示されます。`/sia-bar` ですべてのオプションを表示できます：簡潔／詳細、表示する数値、確認の間隔、言語。Claude の通常のチャット画面にはこの行を表示できません。
- **`/sia-reload`** はプログラムに呼びかけ、何が動いていて何が動いていないかを Claude があなたの言語でその場で伝えます。通常のチャットでは *「Steam Idle Automation との接続を確認して」* と頼むだけです。
- **更新：** プラグインと拡張機能は、プログラムの終了中や更新中も動き続け、その後自動で見つけ直します。プログラムを知らない Claude には、終了中でも短い紹介が渡されます。

## どのアプリを、どの方法で？

| AIアプリ | 方法 | 場所 |
|---|---|---|
| Claude Desktop | *Claude を接続* ボタン | 拡張機能、入力は不要 |
| Claude Code | ターミナルで1行（`claude mcp add …`） | *ほかのAIアプリ…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | JSONを各アプリの `mcp.json`/`settings.json` に貼り付け | *ほかのAIアプリ…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *ほかのAIアプリ…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *ほかのAIアプリ…* |
| URLしか受け付けないアプリ | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *ほかのAIアプリ…* |

クラウド上のWebサイト（chatgpt.com、gemini.google.com）はあなたのPCに直接届きません。上のデスクトップ版やコマンドライン版を使ってください。

## AIにできること

**常に（読み取りのみ）：** 3つのモードの状態と残り時間 · 大きなリスト（数千本のゲーム）を名前・状態・進捗・時間・未解除の実績で検索 · リストの統計 · ゲームを全リストから検索 · ログ（秘密情報は除去） · イベント（完了、目標到達、パッケージ追加） · 17言語のこのマニュアル。

**「操作を許可」のときだけ：** プレイ時間・実績・Free Packagesの開始/停止 · ライブラリ再読み込み · 同時ゲーム数 · 1本のゲームの開始/停止。実績にはさらにチャットでのあなたの *はい* が必要です：AIは必ず先に確認します。

## 安全性

- **初期設定はオフ。** 操作は別の2つ目のスイッチです（一度確認します）。
- **127.0.0.1のみ** で待ち受け――ネットワークやインターネットからは届きません。
- **専用のキー**（スマホのコードとは別）が必要。10回間違えると1分間ロック。*新しいキー* でURLを使うアプリは切断され、`--mcp` 接続のアプリはキーを自動で読み取ります。
- Steam Web APIキー、ログインCookie、スマホのコードやその秘密は決して渡しません。ログ行はフィルタされます。
- Webページからは悪用できません（外部オリジンからのリクエストは拒否）。

## 詳しく知りたい人へ

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

開発者向けの詳細: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).

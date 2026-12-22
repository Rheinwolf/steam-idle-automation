// The Setup window: Welcome → Programs → Check → Install → Done.

import 'dart:async';
import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

import 'backend.dart';
import 'strings.dart';
import 'ui/background.dart';
import 'ui/logo3d.dart';
import 'ui/theme.dart';
import 'ui/widgets.dart';

class SetupApp extends StatelessWidget {
  const SetupApp({super.key, required this.backend, this.startPage = 0});

  final SetupBackend backend;
  final int startPage;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Steam Idle Automation Setup',
      theme: Sia.theme(),
      home: SetupHome(backend: backend, startPage: startPage),
    );
  }
}

/// Progress of one program on the Installing page.
class AppRun {
  /// v4.1.6: the program let go of its games and came back in the new version.
  bool handedOver = false;
  Phase phase = Phase.waiting;
  double? progress;
  int files = 0;
  String? logPath;
  int? exitCode;
  final List<String> recent = [];

  double get overall => switch (phase) {
    Phase.waiting => 0,
    Phase.prepare => 0.03,
    Phase.close || Phase.handover => 0.06,
    Phase.copy => 0.08 + 0.84 * (progress ?? 0.5),
    Phase.register => 0.95,
    Phase.done || Phase.failed => 1,
  };
}

class SetupHome extends StatefulWidget {
  const SetupHome({super.key, required this.backend, this.startPage = 0});

  final SetupBackend backend;
  final int startPage;

  @override
  State<SetupHome> createState() => SetupHomeState();
}

class SetupHomeState extends State<SetupHome> {
  /// Language of the window: the one Windows uses (German or English),
  /// switchable on the welcome page (v3.6.9).
  late bool german = widget.backend.info.german;
  S get s => S(german);
  late int page = math.min(widget.startPage, 1);
  List<AppState>? apps;
  final Set<AppKind> selected = {};
  /// Desktop shortcut per program. Starts as it is now: kept when there is
  /// one, created for a new installation, left out for an installed program
  /// without one (v3.6.9; before, one switch for both).
  final Map<AppKind, bool> desktopIcons = {};
  final Map<AppKind, AppRun> runs = {};
  final Set<AppKind> launched = {};
  bool installing = false;

  SetupInfo get info => widget.backend.info;

  @override
  void initState() {
    super.initState();
    widget.backend.onCloseRequest = askCancel;
    _detect();
  }

  /// CI only: Welcome → Programs → Check → Install → Done without a mouse.
  Future<void> _autopilot() async {
    const wait = Duration(milliseconds: 1500);
    for (final p in [1, 2]) {
      await Future<void>.delayed(wait);
      if (!mounted) return;
      go(p);
    }
    await Future<void>.delayed(wait);
    await startInstall();
    await Future<void>.delayed(wait);
    final failed = runs.values.any((r) => r.phase != Phase.done);
    await widget.backend.quit(failed ? 3 : 0);
  }

  Future<void> _detect() async {
    final found = await widget.backend.detect();
    if (!mounted) return;
    setState(() {
      apps = found.where((a) => a.available).toList();
      // installed programs are pre-selected; with none installed, both are
      selected
        ..clear()
        ..addAll(apps!.where((a) => a.installed).map((a) => a.kind));
      if (selected.isEmpty) selected.addAll(apps!.map((a) => a.kind));
      desktopIcons
        ..clear()
        ..addEntries(apps!.map((a) => MapEntry(a.kind, a.installed ? a.desktopShortcut : true)));
      // previews: jump straight to a later page
      if (widget.startPage == 2) page = 2;
    });
    if (widget.startPage >= 3) unawaited(startInstall());
    if (info.autopilot) unawaited(_autopilot());
  }

  bool get anyUpdate => (apps ?? []).any((a) => selected.contains(a.kind) && a.installed);

  List<AppState> get chosen => (apps ?? []).where((a) => selected.contains(a.kind)).toList();

  Future<void> startInstall() async {
    setState(() {
      page = 3;
      installing = true;
      runs
        ..clear()
        ..addEntries(chosen.map((a) => MapEntry(a.kind, AppRun())));
    });
    await widget.backend.beginInstall(chosen, desktopIcons);
    for (final app in chosen) {
      final run = runs[app.kind]!;
      await for (final e in widget.backend.install(app, desktopIcon: desktopIcons[app.kind] ?? false)) {
        if (!mounted) return;
        setState(() {
          run.phase = e.phase;
          run.handedOver |= e.phase == Phase.handover;
          run.progress = e.progress ?? run.progress;
          run.files = math.max(run.files, e.files);
          run.logPath = e.logPath ?? run.logPath;
          run.exitCode = e.exitCode ?? run.exitCode;
          if (e.file != null) {
            run.recent.insert(0, e.file!);
            if (run.recent.length > 7) run.recent.removeLast();
          }
        });
      }
    }
    await Future<void>.delayed(const Duration(milliseconds: 600));
    if (!mounted) return;
    setState(() {
      installing = false;
      page = 4;
    });
  }

  Future<void> askCancel() async {
    if (installing) return;
    if (page == 4) {
      await widget.backend.quit(0);
      return;
    }
    final yes = await showGeneralDialog<bool>(
      context: context,
      barrierDismissible: true,
      barrierLabel: 'cancel',
      barrierColor: Colors.black.withValues(alpha: 0.55),
      transitionDuration: const Duration(milliseconds: 260),
      transitionBuilder: (context, a, _, child) => Transform.scale(
        scale: 0.9 + 0.1 * Curves.easeOutBack.transform(a.value),
        child: Opacity(opacity: a.value, child: child),
      ),
      pageBuilder: (context, _, _) => Center(
        child: SizedBox(
          width: 380,
          child: Material(
            color: Colors.transparent,
            child: Glass(
              padding: const EdgeInsets.all(26),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  const Icon(Icons.help_outline_rounded, color: Sia.amber, size: 40),
                  const SizedBox(height: 14),
                  Text(s.confirmCancel, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w600)),
                  const SizedBox(height: 22),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      GlowButton(label: s.no, primary: false, onPressed: () => Navigator.pop(context, false)),
                      const SizedBox(width: 12),
                      GlowButton(label: s.yes, onPressed: () => Navigator.pop(context, true)),
                    ],
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
    if (yes == true) await widget.backend.quit(10);
  }

  @override
  Widget build(BuildContext context) {
    final energy = page == 3 ? 1.0 : (page == 4 ? 0.5 : 0.0);
    return Scaffold(
      body: LivingBackground(
        energy: energy,
        child: Column(
          children: [
            _TitleBar(state: this),
            Padding(
              padding: const EdgeInsets.fromLTRB(40, 6, 40, 0),
              child: _StepBar(page: page, s: s),
            ),
            Expanded(
              child: AnimatedSwitcher(
                duration: const Duration(milliseconds: 650),
                switchInCurve: Curves.easeOutCubic,
                switchOutCurve: Curves.easeInCubic,
                transitionBuilder: (child, a) => AnimatedBuilder(
                  animation: a,
                  builder: (context, child) => Opacity(
                    opacity: a.value,
                    child: Transform(
                      alignment: Alignment.center,
                      transform: Matrix4.identity()
                        ..setEntry(3, 2, 0.0011)
                        ..rotateY((1 - a.value) * 0.35)
                        ..scaleByDouble(0.94 + 0.06 * a.value, 0.94 + 0.06 * a.value, 1.0, 1.0),
                      child: child,
                    ),
                  ),
                  child: child,
                ),
                child: KeyedSubtree(key: ValueKey(page), child: _page()),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _page() => switch (page) {
    0 => WelcomePage(state: this),
    1 => ChoosePage(state: this),
    2 => SummaryPage(state: this),
    3 => InstallingPage(state: this),
    _ => DonePage(state: this),
  };

  void go(int p) => setState(() => page = p);

  void update(VoidCallback fn) => setState(fn);
}

class _TitleBar extends StatelessWidget {
  const _TitleBar({required this.state});

  final SetupHomeState state;

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      behavior: HitTestBehavior.translucent,
      onPanStart: (_) => state.widget.backend.startDrag(),
      child: SizedBox(
        height: 44,
        child: Row(
          children: [
            const SizedBox(width: 16),
            Image.asset('assets/icon.png', width: 20, height: 20),
            const SizedBox(width: 10),
            Text(
              '${state.s.title} ${state.info.version} · ${state.s.setupWord}',
              style: const TextStyle(color: Sia.muted, fontSize: 12.5, letterSpacing: 0.4),
            ),
            const Spacer(),
            _WinButton(icon: Icons.remove_rounded, onTap: state.widget.backend.minimize),
            _WinButton(icon: Icons.close_rounded, danger: true, onTap: state.askCancel),
          ],
        ),
      ),
    );
  }
}

class _WinButton extends StatefulWidget {
  const _WinButton({required this.icon, required this.onTap, this.danger = false});

  final IconData icon;
  final VoidCallback onTap;
  final bool danger;

  @override
  State<_WinButton> createState() => _WinButtonState();
}

class _WinButtonState extends State<_WinButton> {
  bool _hover = false;

  @override
  Widget build(BuildContext context) {
    return MouseRegion(
      onEnter: (_) => setState(() => _hover = true),
      onExit: (_) => setState(() => _hover = false),
      child: GestureDetector(
        onTap: widget.onTap,
        child: AnimatedContainer(
          duration: const Duration(milliseconds: 150),
          width: 48,
          height: 44,
          color: _hover
              ? (widget.danger ? const Color(0xFFC42B1C) : Colors.white.withValues(alpha: 0.08))
              : Colors.transparent,
          child: Icon(widget.icon, size: 18, color: _hover ? Colors.white : Sia.muted),
        ),
      ),
    );
  }
}

class _StepBar extends StatelessWidget {
  const _StepBar({required this.page, required this.s});

  final int page;
  final S s;

  @override
  Widget build(BuildContext context) {
    final labels = [s.stepWelcome, s.stepChoose, s.stepSummary, s.stepInstall, s.stepDone];
    return Row(
      children: [
        for (var i = 0; i < labels.length; i++) ...[
          if (i > 0)
            Expanded(
              child: Stack(
                children: [
                  Container(height: 2, color: Colors.white.withValues(alpha: 0.08)),
                  AnimatedFractionallySizedBox(
                    duration: const Duration(milliseconds: 600),
                    curve: Curves.easeInOut,
                    widthFactor: page >= i ? 1 : 0,
                    child: Container(height: 2, decoration: const BoxDecoration(gradient: Sia.accent)),
                  ),
                ],
              ),
            ),
          _StepDot(index: i, label: labels[i], state: page == i ? 1 : (page > i ? 2 : 0)),
        ],
      ],
    );
  }
}

class _StepDot extends StatelessWidget {
  const _StepDot({required this.index, required this.label, required this.state});

  final int index;
  final String label;
  final int state; // 0 todo, 1 current, 2 done

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 8),
      child: Row(
        children: [
          AnimatedContainer(
            duration: const Duration(milliseconds: 400),
            width: 26,
            height: 26,
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              gradient: state > 0 ? Sia.accent : null,
              color: state == 0 ? Colors.white.withValues(alpha: 0.06) : null,
              border: Border.all(color: Colors.white.withValues(alpha: state == 0 ? 0.15 : 0)),
              boxShadow: state == 1 ? [BoxShadow(color: Sia.cyan.withValues(alpha: 0.6), blurRadius: 14)] : null,
            ),
            alignment: Alignment.center,
            child: state == 2
                ? const Icon(Icons.check_rounded, size: 15, color: Colors.white)
                : Text(
                    '${index + 1}',
                    style: TextStyle(
                      fontSize: 12,
                      fontWeight: FontWeight.w700,
                      color: state == 0 ? Sia.muted : Colors.white,
                    ),
                  ),
          ),
          const SizedBox(width: 8),
          Text(
            label,
            style: TextStyle(
              fontSize: 12.5,
              color: state == 0 ? Sia.muted : Sia.text,
              fontWeight: state == 1 ? FontWeight.w700 : FontWeight.w500,
            ),
          ),
        ],
      ),
    );
  }
}

/// Fades and slides its child in after [delay] (staggered entrances).
class Entrance extends StatelessWidget {
  const Entrance({super.key, required this.child, this.delay = 0, this.dy = 18});

  final Widget child;
  final int delay; // ms
  final double dy;

  @override
  Widget build(BuildContext context) {
    final total = 700 + delay;
    return TweenAnimationBuilder<double>(
      tween: Tween(begin: 0, end: 1),
      duration: Duration(milliseconds: total),
      builder: (context, v, child) {
        final local = ((v * total - delay) / 700).clamp(0.0, 1.0);
        final e = Curves.easeOutCubic.transform(local);
        return Opacity(
          opacity: e,
          child: Transform.translate(offset: Offset(0, dy * (1 - e)), child: child),
        );
      },
      child: child,
    );
  }
}

class _BottomBar extends StatelessWidget {
  const _BottomBar({required this.children, this.left});

  final List<Widget> children;
  final Widget? left;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(40, 0, 40, 28),
      child: Row(
        children: [
          ?left,
          const Spacer(),
          for (var i = 0; i < children.length; i++) ...[if (i > 0) const SizedBox(width: 12), children[i]],
        ],
      ),
    );
  }
}

const _headline = TextStyle(fontSize: 34, fontWeight: FontWeight.w700, letterSpacing: -0.5, height: 1.15);
const _body = TextStyle(fontSize: 15, color: Sia.muted, height: 1.5);

class WelcomePage extends StatelessWidget {
  const WelcomePage({super.key, required this.state});

  final SetupHomeState state;

  @override
  Widget build(BuildContext context) {
    final s = state.s;
    final info = state.info;
    return Column(
      children: [
        Expanded(
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 40),
            child: Row(
              children: [
                const Expanded(flex: 5, child: Center(child: Logo3D(size: 170))),
                Expanded(
                  flex: 6,
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Entrance(
                        child: ShaderMask(
                          shaderCallback: (r) => const LinearGradient(colors: [Sia.cyan, Sia.violet]).createShader(r),
                          child: Text(
                            s.title.toUpperCase(),
                            style: const TextStyle(
                              fontSize: 13,
                              letterSpacing: 4,
                              fontWeight: FontWeight.w700,
                              color: Colors.white,
                            ),
                          ),
                        ),
                      ),
                      const SizedBox(height: 10),
                      Entrance(delay: 120, child: Text(s.welcomeHeadline, style: _headline)),
                      const SizedBox(height: 14),
                      Entrance(delay: 240, child: Text(s.welcomeText, style: _body)),
                      const SizedBox(height: 26),
                      Entrance(
                        delay: 380,
                        child: Text(
                          s.detected.toUpperCase(),
                          style: const TextStyle(
                            fontSize: 11,
                            letterSpacing: 2,
                            color: Sia.muted,
                            fontWeight: FontWeight.w700,
                          ),
                        ),
                      ),
                      const SizedBox(height: 10),
                      Wrap(
                        spacing: 10,
                        runSpacing: 10,
                        children: [
                          Entrance(
                            delay: 460,
                            child: _InfoChip(icon: Icons.desktop_windows_rounded, label: s.system, value: info.osName),
                          ),
                          Entrance(
                            delay: 560,
                            child: _InfoChip(icon: Icons.memory_rounded, label: s.architecture, value: info.archLabel),
                          ),
                          Entrance(
                            delay: 660,
                            child: _InfoChip(icon: Icons.new_releases_rounded, label: s.version, value: info.version),
                          ),
                        ],
                      ),
                      const SizedBox(height: 22),
                      Entrance(
                        delay: 760,
                        child: Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            const Icon(Icons.translate_rounded, size: 18, color: Sia.muted),
                            const SizedBox(width: 10),
                            Text(s.language, style: const TextStyle(fontSize: 13, color: Sia.muted)),
                            const SizedBox(width: 12),
                            for (final (de, label) in const [(true, 'Deutsch'), (false, 'English')]) ...[
                              _LangChip(
                                key: ValueKey('lang-${de ? 'de' : 'en'}'),
                                label: label,
                                selected: state.german == de,
                                onTap: () => state.update(() => state.german = de),
                              ),
                              const SizedBox(width: 8),
                            ],
                          ],
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
        _BottomBar(
          children: [GlowButton(label: s.letsGo, icon: Icons.arrow_forward_rounded, onPressed: () => state.go(1))],
        ),
      ],
    );
  }
}

class _LangChip extends StatelessWidget {
  const _LangChip({super.key, required this.label, required this.selected, required this.onTap});

  final String label;
  final bool selected;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return MouseRegion(
      cursor: SystemMouseCursors.click,
      child: GestureDetector(
        onTap: onTap,
        child: AnimatedContainer(
          duration: const Duration(milliseconds: 220),
          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 7),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(20),
            gradient: selected ? Sia.accent : null,
            color: selected ? null : Colors.white.withValues(alpha: 0.08),
            boxShadow: selected ? [BoxShadow(color: Sia.cyan.withValues(alpha: 0.35), blurRadius: 12)] : null,
          ),
          child: Text(label, style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w600)),
        ),
      ),
    );
  }
}

class _InfoChip extends StatelessWidget {
  const _InfoChip({required this.icon, required this.label, required this.value});

  final IconData icon;
  final String label, value;

  @override
  Widget build(BuildContext context) {
    return Glass(
      radius: 14,
      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          ShaderMask(
            shaderCallback: (r) => Sia.accent.createShader(r),
            child: Icon(icon, size: 22, color: Colors.white),
          ),
          const SizedBox(width: 10),
          Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(label, style: const TextStyle(fontSize: 11, color: Sia.muted)),
              Text(value, style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w600)),
            ],
          ),
        ],
      ),
    );
  }
}

/// Status text + colour + icon of a program on the cards and the summary.
(String, Color, IconData) statusOf(AppState a, S s, String version) {
  if (!a.installed) return (s.stateNew, Sia.cyan, Icons.add_circle_outline_rounded);
  final cmp = compareVersions(a.installedVersion!, version);
  if (cmp < 0) return (s.stateUpdate(a.installedVersion!, version), Sia.green, Icons.upgrade_rounded);
  if (cmp == 0) return (s.stateSame(version), Sia.amber, Icons.refresh_rounded);
  return (s.stateNewer(a.installedVersion!), Sia.amber, Icons.warning_amber_rounded);
}

class ChoosePage extends StatelessWidget {
  const ChoosePage({super.key, required this.state});

  final SetupHomeState state;

  @override
  Widget build(BuildContext context) {
    final s = state.s;
    final apps = state.apps;
    return Column(
      children: [
        Expanded(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(40, 26, 40, 10),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Entrance(child: Text(s.chooseHeadline, style: _headline)),
                const SizedBox(height: 8),
                Entrance(delay: 100, child: Text(s.chooseText, style: _body)),
                const SizedBox(height: 22),
                Expanded(
                  child: apps == null
                      ? Center(
                          child: Column(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              const ProgressRing(value: null, size: 90),
                              const SizedBox(height: 14),
                              Text(s.scanning, style: _body),
                            ],
                          ),
                        )
                      : Row(
                          crossAxisAlignment: CrossAxisAlignment.stretch,
                          children: [
                            for (var i = 0; i < apps.length; i++) ...[
                              if (i > 0) const SizedBox(width: 22),
                              Expanded(
                                child: Entrance(
                                  delay: 150 + 140 * i,
                                  dy: 40,
                                  child: _AppCard(state: state, app: apps[i]),
                                ),
                              ),
                            ],
                          ],
                        ),
                ),
                const SizedBox(height: 16),
                Entrance(
                  delay: 450,
                  child: Wrap(
                    spacing: 28,
                    runSpacing: 10,
                    children: [
                      for (final a in apps ?? const <AppState>[])
                        if (state.selected.contains(a.kind))
                          _Toggle(
                            key: ValueKey('desktop-${a.kind.name}'),
                            value: state.desktopIcons[a.kind] ?? false,
                            label: s.desktopIconFor(a.kind == AppKind.python ? s.pythonName : s.flutterName),
                            hint: desktopHint(a, state.desktopIcons[a.kind] ?? false, s).$1,
                            hintColor: desktopHint(a, state.desktopIcons[a.kind] ?? false, s).$2,
                            onChanged: (v) => state.update(() => state.desktopIcons[a.kind] = v),
                          ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
        _BottomBar(
          left: state.selected.isEmpty && apps != null
              ? Text(s.nothingSelected, style: const TextStyle(color: Sia.amber))
              : null,
          children: [
            GlowButton(label: s.back, primary: false, onPressed: () => state.go(0)),
            GlowButton(
              label: s.next,
              icon: Icons.arrow_forward_rounded,
              onPressed: apps == null || state.selected.isEmpty ? null : () => state.go(2),
            ),
          ],
        ),
      ],
    );
  }
}

class _AppCard extends StatelessWidget {
  const _AppCard({required this.state, required this.app});

  final SetupHomeState state;
  final AppState app;

  @override
  Widget build(BuildContext context) {
    final s = state.s;
    final py = app.kind == AppKind.python;
    final sel = state.selected.contains(app.kind);
    final accent = py ? Sia.amber : Sia.cyan;
    final (stText, stColor, stIcon) = statusOf(app, s, state.info.version);
    return TiltCard(
      selected: sel,
      accent: accent,
      onTap: () => state.update(() => sel ? state.selected.remove(app.kind) : state.selected.add(app.kind)),
      child: Padding(
        padding: const EdgeInsets.all(22),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Container(
                  width: 54,
                  height: 54,
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(16),
                    gradient: LinearGradient(colors: py ? [Sia.amber, const Color(0xFF3776AB)] : [Sia.cyan, Sia.blue]),
                    boxShadow: [BoxShadow(color: accent.withValues(alpha: 0.45), blurRadius: 18)],
                  ),
                  child: Icon(py ? Icons.terminal_rounded : Icons.auto_awesome_rounded, color: Colors.white, size: 28),
                ),
                const Spacer(),
                AnimatedSwitcher(
                  duration: const Duration(milliseconds: 300),
                  transitionBuilder: (c, a) => ScaleTransition(
                    scale: CurvedAnimation(parent: a, curve: Curves.easeOutBack),
                    child: c,
                  ),
                  child: Container(
                    key: ValueKey(sel),
                    width: 30,
                    height: 30,
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      gradient: sel ? Sia.accent : null,
                      border: sel ? null : Border.all(color: Colors.white.withValues(alpha: 0.3), width: 2),
                    ),
                    child: sel ? const Icon(Icons.check_rounded, size: 19, color: Colors.white) : null,
                  ),
                ),
              ],
            ),
            const SizedBox(height: 16),
            Text(py ? s.pythonName : s.flutterName, style: const TextStyle(fontSize: 22, fontWeight: FontWeight.w700)),
            const SizedBox(height: 2),
            Text(
              py ? s.pythonTag : s.flutterTag,
              style: TextStyle(fontSize: 13.5, color: accent, fontWeight: FontWeight.w600),
            ),
            const SizedBox(height: 10),
            Expanded(
              child: Text(
                py ? s.pythonBlurb : s.flutterBlurb,
                overflow: TextOverflow.fade,
                style: const TextStyle(fontSize: 13.5, color: Sia.muted, height: 1.45),
              ),
            ),
            AnimatedOpacity(
              duration: const Duration(milliseconds: 250),
              opacity: sel ? 1 : 0.55,
              child: Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  Pill(
                    text: sel ? stText : s.notSelected,
                    color: sel ? stColor : Sia.muted,
                    icon: sel ? stIcon : Icons.remove_circle_outline,
                  ),
                  if (sel && app.running)
                    Pill(
                      text: runningText(app, state.widget.backend.keepGames, s).$1,
                      color: runningText(app, state.widget.backend.keepGames, s).$2,
                      icon: Icons.bolt_rounded,
                    ),
                ],
              ),
            ),
            if (app.location != null) ...[
              const SizedBox(height: 10),
              Row(
                children: [
                  const Icon(Icons.folder_rounded, size: 14, color: Sia.muted),
                  const SizedBox(width: 6),
                  Expanded(
                    child: Text(
                      app.location!,
                      overflow: TextOverflow.ellipsis,
                      style: const TextStyle(fontSize: 12, color: Sia.muted),
                    ),
                  ),
                ],
              ),
            ],
          ],
        ),
      ),
    );
  }
}

/// What happens to a running program, as text + colour.
(String, Color) runningText(AppState a, bool keepGames, S s) =>
    a.live && keepGames ? (s.runningLive, Sia.green) : (s.running, Sia.amber);

/// What happens to a program's desktop shortcut, as text + colour.
(String, Color) desktopHint(AppState a, bool on, S s) {
  if (a.desktopShortcut) return on ? (s.desktopKept, Sia.green) : (s.desktopRemoved, Sia.amber);
  return on ? (s.desktopCreated, Sia.cyan) : (s.desktopNone, Sia.muted);
}

class _Toggle extends StatelessWidget {
  const _Toggle({super.key, required this.value, required this.label, required this.onChanged, this.hint, this.hintColor});

  final bool value;
  final String label;
  final String? hint;
  final Color? hintColor;
  final ValueChanged<bool> onChanged;

  @override
  Widget build(BuildContext context) {
    return MouseRegion(
      cursor: SystemMouseCursors.click,
      child: GestureDetector(
        behavior: HitTestBehavior.opaque, // the gaps between the texts count too
        onTap: () => onChanged(!value),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            AnimatedContainer(
              duration: const Duration(milliseconds: 250),
              width: 46,
              height: 26,
              padding: const EdgeInsets.all(3),
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(20),
                gradient: value ? Sia.accent : null,
                color: value ? null : Colors.white.withValues(alpha: 0.12),
                boxShadow: value ? [BoxShadow(color: Sia.cyan.withValues(alpha: 0.4), blurRadius: 12)] : null,
              ),
              child: AnimatedAlign(
                duration: const Duration(milliseconds: 250),
                curve: Curves.easeOutBack,
                alignment: value ? Alignment.centerRight : Alignment.centerLeft,
                child: Container(
                  width: 20,
                  height: 20,
                  decoration: const BoxDecoration(shape: BoxShape.circle, color: Colors.white),
                ),
              ),
            ),
            const SizedBox(width: 12),
            Text(label, style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w500)),
            if (hint != null) ...[
              const SizedBox(width: 10),
              AnimatedSwitcher(
                duration: const Duration(milliseconds: 200),
                child: Text(hint!, key: ValueKey(hint), style: TextStyle(fontSize: 12.5, color: hintColor ?? Sia.muted)),
              ),
            ],
          ],
        ),
      ),
    );
  }
}

String _mb(int bytes) => '${(bytes / (1024 * 1024)).toStringAsFixed(1)} MB';

class SummaryPage extends StatelessWidget {
  const SummaryPage({super.key, required this.state});

  final SetupHomeState state;

  @override
  Widget build(BuildContext context) {
    final s = state.s;
    final info = state.info;
    final chosen = state.chosen;
    return Column(
      children: [
        Expanded(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(40, 26, 40, 10),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Entrance(child: Text(s.summaryHeadline, style: _headline)),
                const SizedBox(height: 8),
                Entrance(delay: 100, child: Text(s.summaryText, style: _body)),
                const SizedBox(height: 20),
                Expanded(
                  child: SingleChildScrollView(
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        for (var i = 0; i < chosen.length; i++) ...[
                          if (i > 0) const SizedBox(width: 18),
                          Expanded(
                            child: Entrance(
                              delay: 150 + 130 * i,
                              dy: 30,
                              child: _SummaryCard(app: chosen[i], s: s, info: info, keepGames: state.widget.backend.keepGames, desktop: state.desktopIcons[chosen[i].kind] ?? false),
                            ),
                          ),
                        ],
                      ],
                    ),
                  ),
                ),
                if (chosen.any((a) => a.live)) ...[
                  _Toggle(
                    key: const ValueKey('keep-games'),
                    value: state.widget.backend.keepGames,
                    label: s.keepGames,
                    hint: state.widget.backend.keepGames ? s.keepGamesOn : s.keepGamesOff,
                    hintColor: state.widget.backend.keepGames ? Sia.green : Sia.amber,
                    onChanged: (v) => state.update(() => state.widget.backend.keepGames = v),
                  ),
                  const SizedBox(height: 12),
                ],
                Entrance(
                  delay: 420,
                  child: Row(
                    children: [
                      const Icon(Icons.shield_rounded, size: 18, color: Sia.green),
                      const SizedBox(width: 8),
                      Text(s.settingsKept, style: const TextStyle(color: Sia.muted, fontSize: 13.5)),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
        _BottomBar(
          children: [
            GlowButton(label: s.back, primary: false, onPressed: () => state.go(1)),
            GlowButton(
              label: state.anyUpdate ? s.updateNow : s.installNow,
              icon: Icons.rocket_launch_rounded,
              onPressed: state.startInstall,
            ),
          ],
        ),
      ],
    );
  }
}

class _SummaryCard extends StatelessWidget {
  const _SummaryCard({
    required this.app,
    required this.s,
    required this.info,
    required this.desktop,
    required this.keepGames,
  });

  final AppState app;
  final bool desktop;
  final bool keepGames;
  final S s;
  final SetupInfo info;

  @override
  Widget build(BuildContext context) {
    final py = app.kind == AppKind.python;
    final (stText, stColor, stIcon) = statusOf(app, s, info.version);
    final archText = app.installedArch != null && app.installedArch != info.arch
        ? s.archChange(app.installedArch == 'arm64' ? 'ARM64' : 'x64', info.archLabel)
        : info.archLabel;
    Widget row(IconData icon, String label, String value, {Color? color}) => Padding(
      padding: const EdgeInsets.symmetric(vertical: 7),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(icon, size: 17, color: Sia.muted),
          const SizedBox(width: 10),
          SizedBox(
            width: 96,
            child: Text(label, style: const TextStyle(color: Sia.muted, fontSize: 13)),
          ),
          Expanded(
            child: Text(
              value,
              style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w600, color: color ?? Sia.text),
            ),
          ),
        ],
      ),
    );
    return Glass(
      padding: const EdgeInsets.fromLTRB(22, 20, 22, 14),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Icon(py ? Icons.terminal_rounded : Icons.auto_awesome_rounded, color: py ? Sia.amber : Sia.cyan),
              const SizedBox(width: 10),
              Text(
                py ? s.pythonName : s.flutterName,
                style: const TextStyle(fontSize: 19, fontWeight: FontWeight.w700),
              ),
            ],
          ),
          const SizedBox(height: 10),
          Pill(text: stText, color: stColor, icon: stIcon),
          const SizedBox(height: 8),
          row(Icons.memory_rounded, s.archLabel, archText),
          row(Icons.folder_rounded, s.folder, app.location ?? app.target ?? s.folderNew),
          row(Icons.person_rounded, s.forWhom, app.adminInstall ? s.forAll : s.forMe),
          row(Icons.inventory_2_rounded, s.size, app.setupBytes > 0 ? _mb(app.setupBytes) : '–'),
          row(Icons.desktop_windows_rounded, s.desktopShort, desktopHint(app, desktop, s).$1, color: desktopHint(app, desktop, s).$2),
          if (app.running)
            row(Icons.bolt_rounded, s.action, runningText(app, keepGames, s).$1, color: runningText(app, keepGames, s).$2),
        ],
      ),
    );
  }
}

class InstallingPage extends StatelessWidget {
  const InstallingPage({super.key, required this.state});

  final SetupHomeState state;

  String _phase(Phase p, S s) => switch (p) {
    Phase.waiting => s.phaseWaiting,
    Phase.prepare => s.phasePrepare,
    Phase.close => s.phaseClose,
    Phase.handover => s.phaseHandover,
    Phase.copy => s.phaseCopy,
    Phase.register => s.phaseRegister,
    Phase.done => s.phaseDone,
    Phase.failed => s.phaseFailed,
  };

  @override
  Widget build(BuildContext context) {
    final s = state.s;
    final runs = state.runs;
    final chosen = state.chosen;
    final total = runs.isEmpty ? 0.0 : runs.values.map((r) => r.overall).reduce((a, b) => a + b) / runs.length;
    final current = chosen.firstWhere(
      (a) => runs[a.kind]!.phase != Phase.done && runs[a.kind]!.phase != Phase.failed,
      orElse: () => chosen.last,
    );
    final recent = runs[current.kind]?.recent ?? const <String>[];
    final needsAdmin = chosen.any((a) => a.adminInstall);
    return Padding(
      padding: const EdgeInsets.fromLTRB(40, 20, 40, 28),
      child: Row(
        children: [
          Expanded(
            flex: 5,
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                ProgressRing(
                  value: total,
                  size: 250,
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      TweenAnimationBuilder<double>(
                        tween: Tween(end: total * 100),
                        duration: const Duration(milliseconds: 400),
                        builder: (context, v, _) => Text(
                          '${v.round()}%',
                          style: const TextStyle(fontSize: 46, fontWeight: FontWeight.w800, letterSpacing: -1),
                        ),
                      ),
                      Text(
                        state.anyUpdate ? s.updatingHeadline : s.installingHeadline,
                        style: const TextStyle(color: Sia.muted, fontSize: 14),
                      ),
                    ],
                  ),
                ),
                if (needsAdmin) ...[
                  const SizedBox(height: 16),
                  Pill(text: s.adminPrompt, color: Sia.amber, icon: Icons.admin_panel_settings_rounded),
                ],
              ],
            ),
          ),
          const SizedBox(width: 30),
          Expanded(
            flex: 6,
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                for (final app in chosen) ...[
                  _RunRow(app: app, run: runs[app.kind]!, s: s, phaseText: _phase(runs[app.kind]!.phase, s)),
                  const SizedBox(height: 14),
                ],
                const SizedBox(height: 6),
                Glass(
                  padding: const EdgeInsets.fromLTRB(18, 14, 18, 14),
                  child: SizedBox(
                    height: 150,
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          children: [
                            const Icon(Icons.terminal_rounded, size: 15, color: Sia.cyan),
                            const SizedBox(width: 8),
                            Text(
                              s.filesCopied(runs[current.kind]?.files ?? 0),
                              style: const TextStyle(fontSize: 12.5, color: Sia.muted, fontWeight: FontWeight.w600),
                            ),
                          ],
                        ),
                        const SizedBox(height: 8),
                        for (var i = 0; i < recent.length && i < 6; i++)
                          AnimatedOpacity(
                            key: ValueKey('${recent[i]}-$i'),
                            duration: const Duration(milliseconds: 200),
                            opacity: 1 - i * 0.15,
                            child: Text(
                              '${i == 0 ? '›' : ' '} ${recent[i]}',
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(
                                fontFamily: 'Consolas',
                                fontFamilyFallback: const ['DejaVu Sans Mono', 'Liberation Mono', 'Noto Sans Mono', 'monospace'],
                                fontSize: 12.5,
                                color: i == 0 ? Sia.cyan : Sia.muted,
                              ),
                            ),
                          ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class _RunRow extends StatelessWidget {
  const _RunRow({required this.app, required this.run, required this.s, required this.phaseText});

  final AppState app;
  final AppRun run;
  final S s;
  final String phaseText;

  @override
  Widget build(BuildContext context) {
    final py = app.kind == AppKind.python;
    final failed = run.phase == Phase.failed;
    final done = run.phase == Phase.done;
    final color = failed ? Sia.red : (done ? Sia.green : (py ? Sia.amber : Sia.cyan));
    return Glass(
      padding: const EdgeInsets.fromLTRB(18, 14, 18, 16),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Icon(py ? Icons.terminal_rounded : Icons.auto_awesome_rounded, size: 18, color: color),
              const SizedBox(width: 10),
              Text(
                py ? s.pythonName : s.flutterName,
                style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w700),
              ),
              const Spacer(),
              AnimatedSwitcher(
                duration: const Duration(milliseconds: 250),
                child: Row(
                  key: ValueKey(run.phase),
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    if (done) const Icon(Icons.check_circle_rounded, size: 16, color: Sia.green),
                    if (failed) const Icon(Icons.error_rounded, size: 16, color: Sia.red),
                    if (done || failed) const SizedBox(width: 6),
                    Text(
                      phaseText,
                      style: TextStyle(fontSize: 12.5, color: color, fontWeight: FontWeight.w600),
                    ),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          ClipRRect(
            borderRadius: BorderRadius.circular(6),
            child: Stack(
              children: [
                Container(height: 8, color: Colors.white.withValues(alpha: 0.07)),
                TweenAnimationBuilder<double>(
                  tween: Tween(end: run.overall),
                  duration: const Duration(milliseconds: 350),
                  builder: (context, v, _) => FractionallySizedBox(
                    widthFactor: v.clamp(0.0, 1.0),
                    child: Container(
                      height: 8,
                      decoration: BoxDecoration(
                        gradient: LinearGradient(colors: [color, failed ? Sia.red : Sia.violet]),
                        boxShadow: [BoxShadow(color: color.withValues(alpha: 0.6), blurRadius: 10)],
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class DonePage extends StatelessWidget {
  const DonePage({super.key, required this.state});

  final SetupHomeState state;

  @override
  Widget build(BuildContext context) {
    final s = state.s;
    final failed = state.chosen.where((a) => state.runs[a.kind]?.phase == Phase.failed).toList();
    final ok = failed.isEmpty;
    return Stack(
      children: [
        if (ok) const Positioned.fill(child: Confetti()),
        Column(
          children: [
            Expanded(
              child: Center(
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    ok ? const DrawnCheck(size: 120) : const DrawnCheck(size: 120, color: Sia.red),
                    const SizedBox(height: 18),
                    Entrance(delay: 300, child: Text(ok ? s.doneHeadline : s.failedHeadline, style: _headline)),
                    const SizedBox(height: 10),
                    Entrance(
                      delay: 450,
                      child: SizedBox(
                        width: 620,
                        child: Text(
                          ok ? s.doneText : s.failedText(state.runs[failed.first.kind]?.logPath ?? '-'),
                          textAlign: TextAlign.center,
                          style: _body,
                        ),
                      ),
                    ),
                    const SizedBox(height: 22),
                    Wrap(
                      spacing: 16,
                      runSpacing: 12,
                      alignment: WrapAlignment.center,
                      children: [
                        for (var i = 0; i < state.chosen.length; i++)
                          Entrance(
                            delay: 600 + 120 * i,
                            child: _LaunchCard(state: state, app: state.chosen[i]),
                          ),
                      ],
                    ),
                  ],
                ),
              ),
            ),
            _BottomBar(
              children: [
                GlowButton(label: s.finish, icon: Icons.check_rounded, onPressed: () => state.widget.backend.quit(0)),
              ],
            ),
          ],
        ),
      ],
    );
  }
}

class _LaunchCard extends StatelessWidget {
  const _LaunchCard({required this.state, required this.app});

  final SetupHomeState state;
  final AppState app;

  @override
  Widget build(BuildContext context) {
    final s = state.s;
    final py = app.kind == AppKind.python;
    final run = state.runs[app.kind];
    final ok = run?.phase == Phase.done;
    final back = run?.handedOver ?? false; // it came back by itself
    final started = back || state.launched.contains(app.kind);
    return Glass(
      padding: const EdgeInsets.fromLTRB(18, 14, 14, 14),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(py ? Icons.terminal_rounded : Icons.auto_awesome_rounded, color: py ? Sia.amber : Sia.cyan),
          const SizedBox(width: 10),
          Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                py ? s.pythonName : s.flutterName,
                style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 15),
              ),
              Text(
                ok ? '${state.info.version} ${app.installed ? s.updatedOk : s.installedOk}' : s.phaseFailed,
                style: TextStyle(fontSize: 12.5, color: ok ? Sia.green : Sia.red),
              ),
            ],
          ),
          const SizedBox(width: 18),
          if (ok)
            GlowButton(
              label: back ? s.backAgain : (started ? s.started : s.start),
              icon: started ? Icons.check_rounded : Icons.play_arrow_rounded,
              primary: !started,
              onPressed: started
                  ? null
                  : () {
                      state.widget.backend.launch(app);
                      state.update(() => state.launched.add(app.kind));
                    },
            ),
        ],
      ),
    );
  }
}

# v4.1.6 - CI only: the finished Setup updates a RUNNING program (after ci_all_users_update.ps1,
# which leaves an all-users installation behind). A pretend game runs from the program folder:
# the program's own worker with a
# tiny stand-in for the Steam library, so even the main .exe is in use. Checked: the Setup and the window talk to each other,
# the game survives, the program comes back by itself; with /SIACLOSE everything is closed as before.
# v5.0.9: an ended program that Windows cannot let go of does not stop the Setup.
param(
  [Parameter(Mandatory)] [string] $Setup,
  [Parameter(Mandatory)] [string] $Exe,
  [Parameter(Mandatory)] [string] $AppId
)
$ErrorActionPreference = "Stop"
$env:SIA_NO_GUIDE = "1"   # v5.2.9: a fresh installation would begin with the setup assistant
$key = "HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\${AppId}_is1"
$dir = (Get-ItemProperty $key).InstallLocation
$prog = Join-Path $dir $Exe
$helper = Get-ChildItem $dir -Recurse -Filter "steam_worker*.exe" | Select-Object -First 1
$real = if ($helper) { (Get-FileHash $helper.FullName).Hash }
$script:gameId = 0
if (-not $helper) {
  $fake = Join-Path $env:RUNNER_TEMP "steam_api64.dll"
  "__declspec(dllexport) int SteamAPI_Init(void) { return 1; }",
  "__declspec(dllexport) void SteamAPI_RunCallbacks(void) {}",
  "__declspec(dllexport) void SteamAPI_Shutdown(void) {}" | Set-Content "$fake.c" -Encoding ascii
  gcc -shared -static -o $fake "$fake.c"
  if ($LASTEXITCODE -or -not (Test-Path $fake)) { throw "the stand-in for the Steam library was not built" }
}
$version = (Get-Content VERSION -Raw).Trim()

function Test-Live([int] $id) {
  $m = $null
  $found = [Threading.Mutex]::TryOpenExisting("Global\SiaLive-$id", [ref] $m)
  if ($m) { $m.Dispose() }
  return $found
}
function Wait-Until([string] $what, [scriptblock] $check, [int] $seconds = 40) {
  $end = (Get-Date).AddSeconds($seconds)
  while (-not (& $check)) {
    if ((Get-Date) -gt $end) { throw "waited $seconds s in vain: $what" }
    Start-Sleep -Milliseconds 250
  }
}
function Get-Windows { @(Get-Process | Where-Object { $_.Path -eq $prog -and $_.Id -ne $script:gameId }) }
function Start-Game {
  if ($helper) {
    Copy-Item "$env:SystemRoot\System32\PING.EXE" $helper.FullName -Force
    $g = Start-Process $helper.FullName -PassThru -WindowStyle Hidden -ArgumentList "-t", "127.0.0.1"
  } else {
    $env:SteamAppId = "480"   # with it the worker stays one process
    $g = Start-Process $prog -PassThru -WindowStyle Hidden -ArgumentList "--worker", "--appid", "480", "--minutes", "30", "--dll", "`"$fake`""
    Remove-Item Env:SteamAppId
  }
  $script:gameId = $g.Id
  Start-Sleep 5
  if ($g.HasExited) { throw "the pretend game ended by itself" }
  return $g
}
function Invoke-Setup([string] $name, [string[]] $more) {
  Set-ItemProperty $key DisplayVersion "0.0.1"
  $log = Join-Path $env:RUNNER_TEMP "$name.log"
  $p = Start-Process (Resolve-Path $Setup) -Wait -PassThru -ArgumentList (@('/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', "/LOG=$log") + $more)
  Select-String -Path $log -Pattern "SIA-LIVE|Running-program check|set aside|put back|taskkill|RestartManager" | ForEach-Object { Write-Host $_.Line }
  if ($p.ExitCode) { throw "Setup exit code $($p.ExitCode)" }
  if ((Get-ItemProperty $key).DisplayVersion -ne $version) { throw "the Setup did not update" }
  if ($helper -and (Get-FileHash $helper.FullName).Hash -ne $real) { throw "the game helper was not replaced" }
  return $log
}

Get-Windows | Stop-Process -Force
$window = Start-Process $prog -PassThru
Wait-Until "the window offers to be updated while it runs" { Test-Live $window.Id }
$game = Start-Game
Write-Host "== window $($window.Id) and game $($game.Id) run, now the Setup"
$log = Invoke-Setup "live_setup" @()
if (-not (Select-String -Path $log -Pattern "SIA-LIVE: ready")) { throw "the window did not hand its games over" }
if (Select-String -Path $log -Pattern "taskkill") { throw "the Setup closed something" }
if (Test-Path (Join-Path $dir ".sia-setup-request.json")) { throw "the request was left behind" }
Wait-Until "the old window ends" { $window.HasExited }
if ($game.HasExited) { throw "the running game did not survive the Setup" }
Wait-Until "the program comes back by itself" { (Get-Windows).Count -eq 1 -and (Test-Live (Get-Windows)[0].Id) }
$back = (Get-Windows)[0]
Start-Sleep 5
if ($back.HasExited) { throw "the program that came back ended again" }
Write-Host "OK: updated while it ran. Window $($window.Id) -> $($back.Id), game $($game.Id) was never stopped."
Stop-Process -Id $game.Id -Force
Start-Sleep 1

$game = Start-Game
$log = Invoke-Setup "close_setup" @('/SIACLOSE')
if (Select-String -Path $log -Pattern "SIA-LIVE: (possible|asked|ready)") { throw "/SIACLOSE was ignored" }
Wait-Until "the window is closed" { $back.HasExited } 5
Wait-Until "the game is closed" { $game.HasExited } 5
Write-Host "OK: with /SIACLOSE the Setup closes the program first, as before."

# v5.0.9: a program that has ended, but stays in the list of Windows. On a real PC a driver keeps the
# last thread; here a debugger does: it never answers the "process ends" event.
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Threading;
public static class Leftover {
  [DllImport("kernel32.dll", SetLastError = true)] static extern bool DebugActiveProcess(uint pid);
  [DllImport("kernel32.dll")] static extern bool DebugSetProcessKillOnExit(bool kill);
  [DllImport("kernel32.dll", SetLastError = true)] static extern bool WaitForDebugEvent(byte[] e, uint ms);
  [DllImport("kernel32.dll")] static extern bool ContinueDebugEvent(uint pid, uint tid, uint status);
  [DllImport("kernel32.dll")] static extern IntPtr OpenProcess(uint access, bool inherit, uint pid);
  [DllImport("kernel32.dll")] static extern bool TerminateProcess(IntPtr process, uint code);
  [DllImport("kernel32.dll")] static extern bool GetExitCodeProcess(IntPtr process, out uint code);
  [DllImport("kernel32.dll")] static extern bool CloseHandle(IntPtr handle);
  public static readonly ManualResetEvent Ended = new ManualResetEvent(false), Release = new ManualResetEvent(false);
  public static string Problem = "";
  public static void Make(uint pid) {
    var t = new Thread(() => {
      if (!DebugActiveProcess(pid)) { Problem = "DebugActiveProcess " + Marshal.GetLastWin32Error(); Ended.Set(); return; }
      DebugSetProcessKillOnExit(false);
      IntPtr p = OpenProcess(1, false, pid);
      TerminateProcess(p, 7);
      CloseHandle(p);
      var e = new byte[256];
      while (WaitForDebugEvent(e, 20000)) {
        uint kind = BitConverter.ToUInt32(e, 0), id = BitConverter.ToUInt32(e, 4), thread = BitConverter.ToUInt32(e, 8);
        if (kind == 5) { Ended.Set(); Release.WaitOne(); ContinueDebugEvent(id, thread, 0x00010002); return; }
        ContinueDebugEvent(id, thread, 0x00010002);
      }
      Problem = "no end of the process"; Ended.Set();
    });
    t.IsBackground = true;
    t.Start();
  }
  public static uint ExitCode(uint pid) {
    IntPtr p = OpenProcess(0x1000, false, pid);
    if (p == IntPtr.Zero) return 0;
    uint code; GetExitCodeProcess(p, out code); CloseHandle(p);
    return code;
  }
}
"@
Get-Windows | Stop-Process -Force
Start-Sleep 2
$script:gameId = 0
$dead = Start-Process $prog -PassThru
Wait-Until "the window that is going to hang shows its sign" { Test-Live $dead.Id }
[Leftover]::Make($dead.Id)
if (-not [Leftover]::Ended.WaitOne(30000) -or [Leftover]::Problem) { throw "no leftover process: $([Leftover]::Problem)" }
function Test-Listed { [bool](Get-CimInstance Win32_Process -Filter "ProcessId=$($dead.Id)") }
taskkill /F /T /PID $dead.Id 2>&1 | Out-Host
$global:LASTEXITCODE = 0   # it cannot be closed, that is the point
Start-Sleep 2
if (-not (Test-Listed)) { throw "the leftover is not in the list of Windows, this checks nothing" }
if ([Leftover]::ExitCode($dead.Id) -ne 7) { throw "exit code $([Leftover]::ExitCode($dead.Id)) instead of 7" }
Write-Host "== leftover $($dead.Id): ended, still listed, sign still there: $(Test-Live $dead.Id)"
$before = Get-Date
$log = Invoke-Setup "leftover_setup" @()
Write-Host "took $([int]((Get-Date) - $before).TotalSeconds) s"
if (-not (Select-String -Path $log -Pattern "still listed by Windows \($($dead.Id)\)")) { throw "the Setup did not notice the leftover" }
if (Select-String -Path $log -Pattern "taskkill|SIA-LIVE: asked") { throw "the Setup took the leftover for a running program" }
if (-not (Test-Listed)) { throw "the leftover went away too early, this checks nothing" }
$next = Start-Process $prog -PassThru
Wait-Until "the new version starts next to the leftover" { Test-Live $next.Id }
$log = Invoke-Setup "leftover_live_setup" @()
if (-not (Select-String -Path $log -Pattern "SIA-LIVE: ready")) { throw "the leftover kept the Setup from talking to the running window" }
[Leftover]::Release.Set() | Out-Null
Write-Host "OK: a leftover that nobody can close does not stop the Setup."

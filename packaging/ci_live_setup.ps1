# v4.1.6 - CI only: the finished Setup updates a RUNNING program (after ci_all_users_update.ps1,
# which leaves an all-users installation behind). A pretend game runs from the program folder:
# Flutter - ping.exe under the name of the game helper; Python - the program's own worker with a
# tiny stand-in for the Steam library, so even the main .exe is in use. Checked: the Setup and the window talk to each other,
# the game survives, the program comes back by itself; with /SIACLOSE everything is closed as before.
param(
  [Parameter(Mandatory)] [string] $Setup,
  [Parameter(Mandatory)] [string] $Exe,
  [Parameter(Mandatory)] [string] $AppId
)
$ErrorActionPreference = "Stop"
$env:SIA_NO_WELCOME = "1"   # nobody is here to press the button of the welcome screen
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

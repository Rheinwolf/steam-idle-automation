# v3.9.3 – CI only: the built-in updater with a real all-users installation.
# Installs the finished Setup into Program Files, starts the program, lets the
# updater's helper (--apply-update) swap the files underneath it and checks the
# result: exit codes, files, "Apps & Features" version, the running program and
# the start of the new one. GitHub's Windows runners have admin rights already,
# so Windows asks nothing here.
param(
  [Parameter(Mandatory)] [string] $Setup,
  [Parameter(Mandatory)] [string] $Zip,
  [Parameter(Mandatory)] [string] $Exe,
  [Parameter(Mandatory)] [string] $AppId,
  [switch] $AiBridge   # also keep "--mcp" open like Claude Desktop does (Python program only)
)
$ErrorActionPreference = "Stop"
$env:SIA_NO_GUIDE = "1"   # v5.2.9: a fresh installation would begin with the setup assistant

$p = Start-Process (Resolve-Path $Setup) -Wait -PassThru -ArgumentList '/VERYSILENT', '/SUPPRESSMSGBOXES', '/ALLUSERS', '/NORESTART'
if ($p.ExitCode) { throw "Setup exit code $($p.ExitCode)" }
$key = "HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\${AppId}_is1"
$dir = (Get-ItemProperty $key).InstallLocation
$prog = Join-Path $dir $Exe
Write-Host "installed for all users: $dir"
if (-not $dir.StartsWith($env:ProgramFiles) -or -not (Test-Path $prog)) { throw "not installed in Program Files" }

# The same program plus one extra file, so a swap can be told apart.
$new = Join-Path $env:TEMP "all users update.zip"   # where the program downloads to; with spaces: checks the quoting too
Copy-Item $Zip $new -Force
$marker = Join-Path $env:RUNNER_TEMP "update_marker.txt"
Set-Content $marker "9.9.9"
Compress-Archive -Path $marker -DestinationPath $new -Update
$sha = (Get-FileHash $new -Algorithm SHA256).Hash.ToLower()

# The bridge an AI app starts and keeps open: it has to survive every update.
function Ask-Bridge([string] $method, [int] $id) {
  $bridge.StandardInput.WriteLine("{`"jsonrpc`":`"2.0`",`"id`":$id,`"method`":`"$method`"}")
  $bridge.StandardInput.Flush()
  $answer = $bridge.StandardOutput.ReadLineAsync()
  if (-not $answer.Wait(30000)) { throw "the AI bridge does not answer $method" }
  if (-not $answer.Result -or -not $answer.Result.Contains('"result"')) { throw "the AI bridge answered ${method}: $($answer.Result)" }
}
if ($AiBridge) {
  $si = [Diagnostics.ProcessStartInfo]::new($prog, "--mcp")
  $si.UseShellExecute = $false
  $si.RedirectStandardInput = $si.RedirectStandardOutput = $true
  $bridge = [Diagnostics.Process]::Start($si)
  Ask-Bridge "tools/list" 1
}

$running = Start-Process $prog -PassThru
Start-Sleep 8
if ($running.HasExited) { throw "the program ended by itself (exit $($running.ExitCode))" }

function Invoke-Helper([string] $hash) {
  $h = Start-Process $prog -Wait -PassThru -Verb RunAs -ArgumentList "--apply-update", "`"$new`"", $hash, "9.9.9"
  return $h.ExitCode
}
$code = Invoke-Helper ("0" * 64)
if ($code -ne 21) { throw "a changed update file must be refused with 21, got $code" }
if (Test-Path (Join-Path $dir "update_marker.txt")) { throw "a refused update changed the program folder" }
# v5.0.8: an installation from the time of "(Python-Tkinter)" gets its new names from the program itself.
$old = "Steam Idle Automation (Python-Tkinter)"
$menu = [Environment]::GetFolderPath("CommonPrograms")
$desk = [Environment]::GetFolderPath("CommonDesktopDirectory")
function Set-OldNames {
  New-Item -ItemType Directory (Join-Path $menu $old) -Force | Out-Null
  Move-Item (Join-Path $menu "Steam Idle Automation.lnk") (Join-Path $menu "$old\$old.lnk") -Force
  Copy-Item (Join-Path $menu "$old\$old.lnk") (Join-Path $menu "$old\$old entfernen.lnk") -Force
  Copy-Item (Join-Path $menu "$old\$old.lnk") (Join-Path $desk "$old.lnk") -Force
  Remove-Item (Join-Path $desk "Steam Idle Automation.lnk") -ErrorAction SilentlyContinue
  Set-ItemProperty $key DisplayName "Steam Idle Automation (Python/Tkinter) 5.0.7"
}
function Test-NewNames([string] $who) {
  if (Test-Path (Join-Path $menu $old)) { throw "${who}: the old Start menu folder is still there" }
  if (Test-Path (Join-Path $desk "$old.lnk")) { throw "${who}: the old desktop shortcut is still there" }
  foreach ($d in $menu, $desk) { if (-not (Test-Path (Join-Path $d "Steam Idle Automation.lnk"))) { throw "${who}: no new shortcut in $d" } }
  $title = (Get-ItemProperty $key).DisplayName
  if ($title -match "Python") { throw "${who}: Installed apps shows '$title'" }
  Write-Host "OK: new names, by $who ($title)"
}
Set-OldNames
$code = Invoke-Helper $sha
if ($code -ne 0) { throw "update helper exit code $code" }

if (-not (Test-Path (Join-Path $dir "update_marker.txt"))) { throw "the new files are not in place" }
Test-NewNames "the update helper"
if (Test-Path (Join-Path $dir ".sia-update.zip")) { throw "the update file was left in the program folder" }
$reg = Get-ItemProperty $key
Write-Host "Apps & Features: $($reg.DisplayName) / $($reg.DisplayVersion)"
if ($reg.DisplayVersion -ne "9.9.9") { throw "Apps & Features still shows $($reg.DisplayVersion)" }
$running.Refresh()
if ($running.HasExited) { throw "the running program did not survive the update" }
Stop-Process -Id $running.Id -Force
Start-Sleep 2

$again = Start-Process $prog -PassThru
Start-Sleep 8
if ($again.HasExited) { throw "the updated program does not start (exit $($again.ExitCode))" }
if ($AiBridge) {
  Ask-Bridge "prompts/list" 2
  Write-Host "OK: the AI bridge survived the one-click update."
  # Only the bridge is left now: the Setup must neither ask nor close it.
  Stop-Process -Id $again.Id -Force
  Start-Sleep 2
  $log = Join-Path $env:RUNNER_TEMP "bridge_setup.log"
  $p = Start-Process (Resolve-Path $Setup) -Wait -PassThru -ArgumentList '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', "/LOG=$log"
  Select-String -Path $log -Pattern "Running-program check|set aside|put back|taskkill|RestartManager" | ForEach-Object { $_.Line }
  if ($p.ExitCode) { throw "Setup with a running AI bridge: exit code $($p.ExitCode)" }
  if (Select-String -Path $log -Pattern "taskkill") { throw "the Setup closed the AI bridge" }
  if (-not (Select-String -Path $log -Pattern "file\(s\) in use set aside")) { throw "the Setup did not notice the AI bridge" }
  if ($bridge.HasExited) { throw "the AI bridge did not survive the Setup" }
  Ask-Bridge "resources/list" 3
  if ((Get-ItemProperty $key).DisplayVersion -eq "9.9.9") { throw "the Setup did not update" }
  $again = Start-Process $prog -PassThru
  Start-Sleep 8
  if ($again.HasExited) { throw "the program does not start after the Setup (exit $($again.ExitCode))" }
  $bridge.StandardInput.Close()
  if (-not $bridge.WaitForExit(15000)) { throw "the AI bridge does not end with the AI app" }
  Write-Host "OK: the AI bridge also survived the Setup."
}
Stop-Process -Id $again.Id -Force

# v4.2.0: the permission to update without a question of Windows (update_permission.*). The task runs
# with system rights and without a screen; there is nothing newer than this version, so it ends with 30.
function Run-Program([string[]] $arguments) {
  $x = Start-Process $prog -PassThru -ArgumentList $arguments
  if (-not $x.WaitForExit(60000)) { $x.Kill(); throw "$arguments does not end" }
  return $x.ExitCode
}
$task = if ($Exe -eq "SteamIdleAutomation.exe") { "Update Python" } else { "Update Flutter" }
$code = Run-Program "--update-permission", "on"
if ($code -ne 0) { throw "the permission was not given: exit code $code" }
$service = New-Object -ComObject Schedule.Service
$service.Connect()
$folder = $service.GetFolder("\Steam Idle Automation")
$registered = $folder.GetTask($task)
$rights = $registered.GetSecurityDescriptor(4)
Write-Host $registered.Xml
Write-Host "rights: $rights"
if ($registered.Xml -notmatch "--update-task" -or $registered.Xml -notmatch "S-1-5-18") { throw "the task is not what it should be" }
if ($rights -match ";;;(WD|BU|AU)\)" -or $rights -match "\(A;[^)]*(FA|FW|GA|GW|WD|WO)[^)]*;;;IU\)") { throw "normal users could change the task" }
if ($rights -notmatch ";;;IU\)") { throw "a signed-in person may not start the task" }
$result = Join-Path $dir ".sia-update-result.json"
function Invoke-Task {
  Remove-Item $result -ErrorAction SilentlyContinue
  schtasks.exe /Run /TN "\Steam Idle Automation\$task" | Out-Host
  if ($LASTEXITCODE) { throw "the task does not start" }
  $until = (Get-Date).AddSeconds(90)
  while (-not (Test-Path $result)) {
    if ((Get-Date) -gt $until) { schtasks.exe /Query /TN "\Steam Idle Automation\$task" /V /FO LIST | Out-Host; throw "the task left no answer" }
    Start-Sleep 1
  }
  Start-Sleep 2   # the task has to end before it can run again
  $text = Get-Content $result -Raw
  Write-Host "answer of the task: $text"
  return $text | ConvertFrom-Json
}
Set-OldNames
$answer = Invoke-Task
if ($answer.code -ne 31) { throw "the task did not change the old names: $($answer.code)" }
Test-NewNames "the update task"
$answer = Invoke-Task
# Without a login GitHub answers only 60 questions an hour, and the runners share their addresses.
if ($answer.code -notin 0, 30 -and $answer.detail -notmatch "403|429|rate limit") { throw "the task ended with $($answer.code)" }
$code = Run-Program "--update-permission", "off"
if ($code -ne 0) { throw "the permission was not taken back: exit code $code" }
if ($folder.GetTasks(1).Count) { throw "the task is still there" }
# The uninstaller takes it along, too.
$code = Run-Program "--update-permission", "on"
if ($code -ne 0) { throw "the permission was not given again: exit code $code" }
$p = Start-Process (Join-Path $dir "unins000.exe") -Wait -PassThru -ArgumentList '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART'
$until = (Get-Date).AddSeconds(30)
while ($folder.GetTasks(1).Count) {
  if ((Get-Date) -gt $until) { throw "the uninstaller left the task behind" }
  Start-Sleep 1
}
# ci_live_setup.ps1 goes on with an all-users installation.
$p = Start-Process (Resolve-Path $Setup) -Wait -PassThru -ArgumentList '/VERYSILENT', '/SUPPRESSMSGBOXES', '/ALLUSERS', '/NORESTART'
if ($p.ExitCode) { throw "Setup exit code $($p.ExitCode) after the uninstallation" }
Write-Host "OK: one permission, the task runs without a screen, and it is gone after the uninstallation."
Write-Host "OK: all-users update without a Setup, the running program stayed alive, the new one starts."

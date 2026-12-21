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
$code = Invoke-Helper $sha
if ($code -ne 0) { throw "update helper exit code $code" }

if (-not (Test-Path (Join-Path $dir "update_marker.txt"))) { throw "the new files are not in place" }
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
Write-Host "OK: all-users update without a Setup, the running program stayed alive, the new one starts."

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
  [Parameter(Mandatory)] [string] $AppId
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
$new = Join-Path $env:RUNNER_TEMP "all users update.zip"   # with spaces: checks the quoting too
Copy-Item $Zip $new -Force
$marker = Join-Path $env:RUNNER_TEMP "update_marker.txt"
Set-Content $marker "9.9.9"
Compress-Archive -Path $marker -DestinationPath $new -Update
$sha = (Get-FileHash $new -Algorithm SHA256).Hash.ToLower()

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
Stop-Process -Id $again.Id -Force
Write-Host "OK: all-users update without a Setup, the running program stayed alive, the new one starts."

# v3.6.8: the Windows Setup without a window (/VERYSILENT), the way winget runs it. An update leaves the
# desktop as it is, and a program that could not be installed never ends with exit code 0.
# Used by tests.yml; the program has to be installed for this user already.
param([Parameter(Mandatory)][string]$Setup)
$ErrorActionPreference = "Stop"
$name = "Steam Idle Automation"
$key = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}_is1"
$dir = (Get-ItemProperty $key).InstallLocation
$desk = [Environment]::GetFolderPath("Desktop")
$lnk = Join-Path $desk "$name.lnk"
$old = Join-Path $desk "$name (Python-Tkinter).lnk"   # until v2.6.9
$log = Join-Path $env:TEMP "silent-setup.log"
$wrong = @()   # everything is tried, so one run shows all that is wrong

function Run([string[]]$more) {
  $p = Start-Process (Resolve-Path $Setup) -Wait -PassThru -ArgumentList (@('/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', "/LOG=$log") + $more)
  Select-String -Path $log -Pattern "MERGETASKS=" | ForEach-Object { Write-Host "  $($_.Line)" }
  Write-Host "  exit code $($p.ExitCode), on the desktop: $((Get-ChildItem $desk -Filter "$name*.lnk").Name -join ', ')"
  return $p.ExitCode
}
function Check([string]$what, [bool]$ok) {
  if ($ok) { Write-Host "OK: $what" } else { Write-Host "::error::$what"; $script:wrong += $what }
}

$code = Run '/MERGETASKS=desktopicon'
Check "asked for the desktop shortcut: it is there" ($code -eq 0 -and (Test-Path $lnk))
if (-not (Test-Path $lnk)) { throw "no shortcut to go on with" }
Copy-Item $lnk "$env:TEMP\kept.lnk" -Force

$code = Run
Check "an update without a word about the desktop keeps the shortcut" ($code -eq 0 -and (Test-Path $lnk))

Remove-Item $lnk -ErrorAction SilentlyContinue
$code = Run
Check "a shortcut the user has deleted stays away" ($code -eq 0 -and -not (Test-Path $lnk))

Copy-Item "$env:TEMP\kept.lnk" $old
$code = Run
Check "the shortcut with the old name becomes the new one" ($code -eq 0 -and (Test-Path $lnk) -and -not (Test-Path $old))

Copy-Item "$env:TEMP\kept.lnk" $lnk -Force
$code = Run '/MERGETASKS="!desktopicon"'
Check "a No on the command line removes the shortcut" ($code -eq 0 -and -not (Test-Path $lnk))

# A folder where a file has to go: the program's own Setup has to give up. (A locked file does not
# do: Windows then closes whoever holds it, which would be this script.)
$file = Join-Path $dir "installed.flag"
Remove-Item $file
New-Item -ItemType Directory (Join-Path $file "in the way") | Out-Null
$code = Run
Remove-Item $file -Recurse
$inner = Join-Path $env:TEMP "SteamIdleAutomation-Combo-python.log"
Get-Content $inner -Tail 12 | ForEach-Object { Write-Host "  | $_" }
if (Select-String -Path $inner -Pattern "Installation process succeeded" -CaseSensitive -Quiet) { throw "the folder did not stop the program's Setup, nothing was tried here" }
Check "a failed installation does not end with exit code 0" ($code -ne 0)

$code = Run
Check "with the folder gone it works" ($code -eq 0)

if ($wrong) { throw "$($wrong.Count) wrong: $($wrong -join '; ')" }

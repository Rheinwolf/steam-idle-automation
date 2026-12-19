; Inno Setup script for the Steam Idle Automation combo Setup (Windows x64).
;
; ONE Setup for BOTH programs. It does not install anything itself: it carries
; the two normal Setups (Python/Tkinter and Flutter/Dart) and runs the ones
; the user ticks, silently, one after the other. So each program keeps its own
; name, folder, Start menu entry, uninstaller and update check – exactly as if
; its own Setup had been run. Started again later, the combo Setup updates the
; installed programs in place (it is the combo updater as well).
;
; Compile (both sub-Setups must already be in ..\dist):
;   iscc /DAppVersion=3.0.1 packaging\installer_combo.iss

#ifndef AppVersion
  #define AppVersion "3.0.1"
#endif
#ifndef PySetup
  #define PySetup "SteamIdleAutomation-v" + AppVersion + "-Python-Tkinter-Setup.exe"
#endif
#ifndef FlutterSetup
  #define FlutterSetup "SteamIdleAutomation-v" + AppVersion + "-Flutter-Dart-Setup.exe"
#endif

#define AppName "Steam Idle Automation (Python/Tkinter + Flutter/Dart)"
#define AppPublisher "Rheinwolf"
#define AppURL "https://github.com/Rheinwolf/steam-idle-automation"

; Must match packaging\installer.iss and packaging\installer_flutter.iss
; (tests\test_combo_installer.py checks this).
#define PyAppId "{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}"
#define FlutterAppId "{7E84A2F3-4C19-4C87-A923-9E2E5F3D7A01}"
#define PyExe "SteamIdleAutomation.exe"
#define FlutterExe "steam_idle_preview.exe"

[Setup]
; The combo Setup has no folder and no uninstaller of its own: the two
; programs register themselves (and can be removed one by one).
AppId={{5C1A9E3D-2B47-4F80-9D6A-8E4B3C7F1A25}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppURL}
AppSupportURL={#AppURL}/issues
AppUpdatesURL={#AppURL}/releases
CreateAppDir=no
Uninstallable=no
DisableProgramGroupPage=yes
DisableReadyPage=no
LicenseFile=..\LICENSE
OutputDir=..\dist
OutputBaseFilename=SteamIdleAutomation-v{#AppVersion}-Combo-Setup
SetupIconFile=..\assets\icon.ico
; The sub-Setups are already compressed: storing them again saves build time.
Compression=lzma2/fast
SolidCompression=no
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog commandline
CloseApplications=no

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "german"; MessagesFile: "compiler:Languages\German.isl"

[CustomMessages]
english.CompPython=Steam Idle Automation (Python/Tkinter) – classic program
german.CompPython=Steam Idle Automation (Python/Tkinter) – klassisches Programm
english.CompFlutter=Steam Idle Automation (Flutter/Dart) – modern program
german.CompFlutter=Steam Idle Automation (Flutter/Dart) – modernes Programm
english.TypeBoth=Both programs
german.TypeBoth=Beide Programme
english.TypeCustom=Choose programs
german.TypeCustom=Programme auswählen
english.Installing=Installing %1 …
german.Installing=Installiere %1 …
english.Failed=%1 could not be installed (code %2).%n%nDetails: %3
german.Failed=%1 konnte nicht installiert werden (Code %2).%n%nDetails: %3
english.MemoTitle=Programs:
german.MemoTitle=Programme:
english.MemoNew=new installation
german.MemoNew=neu installieren
english.MemoUpdate=update %1 → %2
german.MemoUpdate=Update %1 → %2
english.MemoSame=reinstall %1
german.MemoSame=%1 neu installieren
english.MemoFolder=folder
german.MemoFolder=Ordner
english.MemoSeparate=Each program gets its own folder, shortcut, uninstaller and update check.
german.MemoSeparate=Jedes Programm bekommt eigenen Ordner, eigene Verknüpfung, eigenen Deinstaller und eigene Update-Prüfung.
english.LaunchPython=Start Steam Idle Automation (Python/Tkinter)
german.LaunchPython=Steam Idle Automation (Python/Tkinter) starten
english.LaunchFlutter=Start Steam Idle Automation (Flutter/Dart)
german.LaunchFlutter=Steam Idle Automation (Flutter/Dart) starten

[Types]
Name: "both"; Description: "{cm:TypeBoth}"
Name: "custom"; Description: "{cm:TypeCustom}"; Flags: iscustom

[Components]
Name: "flutter"; Description: "{cm:CompFlutter}"; Types: both
Name: "python"; Description: "{cm:CompPython}"; Types: both

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "..\dist\{#FlutterSetup}"; DestDir: "{tmp}"; DestName: "flutter-setup.exe"; Components: flutter; Flags: ignoreversion deleteafterinstall
Source: "..\dist\{#PySetup}"; DestDir: "{tmp}"; DestName: "python-setup.exe"; Components: python; Flags: ignoreversion deleteafterinstall

[Run]
Filename: "{code:InstalledExe|flutter}"; Description: "{cm:LaunchFlutter}"; Components: flutter; Check: ExeExists('flutter'); Flags: nowait postinstall skipifsilent
Filename: "{code:InstalledExe|python}"; Description: "{cm:LaunchPython}"; Components: python; Check: ExeExists('python'); Flags: nowait postinstall skipifsilent unchecked

#include "close_running.isi"

[Code]
const
  UninstallRoot = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\';

var
  InstallError: String;

function AppIdOf(App: String): String;
begin
  if App = 'python' then Result := '{#PyAppId}' else Result := '{#FlutterAppId}';
end;

function DisplayNameOf(App: String): String;
begin
  if App = 'python' then
    Result := 'Steam Idle Automation (Python/Tkinter)'
  else
    Result := 'Steam Idle Automation (Flutter/Dart)';
end;

function ExeNameOf(App: String): String;
begin
  if App = 'python' then Result := '{#PyExe}' else Result := '{#FlutterExe}';
end;

{ Where an existing installation is registered: 'admin' (all users),
  'user' (current user) or '' (not installed). }
function FindInstall(App: String; var Location, Version: String): String;
var
  Key: String;
begin
  Result := '';
  Location := '';
  Version := '';
  Key := UninstallRoot + AppIdOf(App) + '_is1';
  if RegQueryStringValue(HKLM64, Key, 'InstallLocation', Location) then
    Result := 'admin'
  else if RegQueryStringValue(HKLM32, Key, 'InstallLocation', Location) then
    Result := 'admin'
  else if RegQueryStringValue(HKCU, Key, 'InstallLocation', Location) then
    Result := 'user';
  if Result = 'admin' then begin
    if not RegQueryStringValue(HKLM64, Key, 'DisplayVersion', Version) then
      RegQueryStringValue(HKLM32, Key, 'DisplayVersion', Version);
  end else if Result = 'user' then
    RegQueryStringValue(HKCU, Key, 'DisplayVersion', Version);
end;

function InstalledExe(App: String): String;
var
  Location, Version: String;
begin
  Result := '';
  if FindInstall(App, Location, Version) <> '' then
    Result := AddBackslash(Location) + ExeNameOf(App);
end;

function ExeExists(App: String): Boolean;
var
  Exe: String;
begin
  Exe := InstalledExe(App);
  Result := (Exe <> '') and FileExists(Exe);
end;

{ Command line for a sub-Setup: silent, and in the same mode (all users /
  current user) as an existing installation, so an update never creates a
  second copy. A new installation follows the mode of this combo Setup. }
function SubParams(App: String): String;
var
  Location, Version, Mode: String;
begin
  Result := '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP- /CLOSEAPPLICATIONS /NORESTARTAPPLICATIONS';
  Mode := FindInstall(App, Location, Version);
  if Mode = '' then begin
    if IsAdminInstallMode then Mode := 'admin' else Mode := 'user';
  end;
  if Mode = 'admin' then
    Result := Result + ' /ALLUSERS'
  else
    Result := Result + ' /CURRENTUSER';
  { Ticked: create/keep the shortcut. Unticked: remove it on an update. }
  if WizardIsTaskSelected('desktopicon') then
    Result := Result + ' /MERGETASKS="desktopicon"'
  else
    Result := Result + ' /MERGETASKS="!desktopicon"';
  Result := Result + ' /LOG="' + ExpandConstant('{%TEMP}') + '\SteamIdleAutomation-Combo-' + App + '.log"';
end;

function RunSub(App, FileName: String): Boolean;
var
  ResultCode: Integer;
  LogFile: String;
begin
  WizardForm.StatusLabel.Caption := FmtMessage(CustomMessage('Installing'), [DisplayNameOf(App)]);
  WizardForm.FilenameLabel.Caption := '';
  Log('Running ' + FileName + ' ' + SubParams(App));
  { ShellExec instead of Exec: a sub-Setup that must raise its rights for an
    all-users installation can show the Windows UAC prompt. }
  if not ShellExec('', ExpandConstant('{tmp}\') + FileName, SubParams(App), '',
                   SW_SHOWNORMAL, ewWaitUntilTerminated, ResultCode) then
    Result := False
  else
    Result := (ResultCode = 0);
  if not Result then begin
    LogFile := ExpandConstant('{%TEMP}') + '\SteamIdleAutomation-Combo-' + App + '.log';
    InstallError := InstallError + FmtMessage(CustomMessage('Failed'), [DisplayNameOf(App), IntToStr(ResultCode), LogFile]) + #13#10#13#10;
  end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then begin
    InstallError := '';
    { Flutter first: it is the main program and keeps the original AppId. }
    if WizardIsComponentSelected('flutter') then RunSub('flutter', 'flutter-setup.exe');
    if WizardIsComponentSelected('python') then RunSub('python', 'python-setup.exe');
    if InstallError <> '' then
      SuppressibleMsgBox(Trim(InstallError), mbError, MB_OK, IDOK);
  end;
end;

{ Ready page: which program is new, which gets an update, and from which
  version to which. }
function MemoLine(App: String): String;
var
  Location, Version, State: String;
begin
  if FindInstall(App, Location, Version) = '' then
    State := CustomMessage('MemoNew')
  else if Version = '{#AppVersion}' then
    State := FmtMessage(CustomMessage('MemoSame'), [Version])
  else
    State := FmtMessage(CustomMessage('MemoUpdate'), [Version, '{#AppVersion}']);
  Result := '      ' + DisplayNameOf(App) + ': ' + State;
  if Location <> '' then
    Result := Result + ' (' + CustomMessage('MemoFolder') + ': ' + RemoveBackslash(Location) + ')';
end;

function UpdateReadyMemo(Space, NewLine, MemoUserInfoInfo, MemoDirInfo, MemoTypeInfo,
  MemoComponentsInfo, MemoGroupInfo, MemoTasksInfo: String): String;
begin
  Result := CustomMessage('MemoTitle') + NewLine;
  if WizardIsComponentSelected('flutter') then Result := Result + MemoLine('flutter') + NewLine;
  if WizardIsComponentSelected('python') then Result := Result + MemoLine('python') + NewLine;
  Result := Result + NewLine + CustomMessage('MemoSeparate');
  if MemoTasksInfo <> '' then
    Result := Result + NewLine + NewLine + MemoTasksInfo;
end;

{ Before the wizard: is one of the installed programs running? Offer to
  close it (the sub-Setups would otherwise have to do it without asking). }
<event('InitializeSetup')>
function ComboInitializeSetup: Boolean;
var
  Dirs: TArrayOfString;
begin
  SetArrayLength(Dirs, 2);
  Dirs[0] := SiaInstallDir('{#PyAppId}_is1');
  Dirs[1] := SiaInstallDir('{#FlutterAppId}_is1');
  Result := SiaAskAndClose('Steam Idle Automation', Dirs,
                           SiaSplit('{#PyExe},{#FlutterExe},steam_worker.exe'), not WizardSilent);
end;

function ShortcutOnDesktop(const Name: String): Boolean;
begin
  Result := FileExists(ExpandConstant('{userdesktop}\') + Name + '.lnk') or
            FileExists(ExpandConstant('{commondesktop}\') + Name + '.lnk');
end;

var
  ComboTasksPrepared: Boolean;

{ The desktop checkbox starts ticked when a program's shortcut is on the
  desktop right now, so an update keeps it unless the user unticks it. }
<event('CurPageChanged')>
procedure ComboCurPageChanged(CurPageID: Integer);
begin
  if (CurPageID <> wpSelectTasks) or ComboTasksPrepared or WizardSilent then exit;
  ComboTasksPrepared := True;
  if ShortcutOnDesktop('Steam Idle Automation (Python-Tkinter)') or
     ShortcutOnDesktop('Steam Idle Automation (Flutter-Dart)') then
    WizardSelectTasks('desktopicon');
end;

; Inno Setup script for the Steam Idle Automation Windows Setup (v3.6.7).
;
; ONE Setup for Windows: both programs (Python/Tkinter and Flutter/Dart) and
; both architectures (x64 and ARM64). It picks the build that fits this PC by
; itself. It does not install anything itself: it carries the normal Setups
; of the two programs and runs the ones the user picks, silently, one after
; the other. So each program keeps its own name, folder, Start menu entry,
; uninstaller and update check – exactly as if its own Setup had been run.
; Started again later, it updates the installed programs in place.
;
; The look: a separate, animated Setup window (Flutter, installer_ui/) is
; unpacked to the temp folder and started. It shows what is installed, what
; gets updated (from which version to which), runs the program Setups and
; shows their progress live. When that window cannot start (for example on an
; old Windows 10 on ARM, which cannot run x64 programs) this Setup falls back
; to the classic Inno Setup wizard below, which does the same job. Silent
; runs (/VERYSILENT, used by tests and scripts) always use the classic path.
;
; Compile (the program Setups must already be in ..\dist, the Setup window in
; ..\installer_ui\build\windows\x64\runner\Release):
;   iscc /DAppVersion=3.6.7 packaging\installer_combo.iss
; Optional: /DPyFilesX64=N /DPyFilesArm64=N /DFlFilesX64=N /DFlFilesArm64=N
; (number of program files, for the percentage on the Installing page).

#ifndef AppVersion
  #define AppVersion "3.0.1"
#endif
#define Base "SteamIdleAutomation-v" + AppVersion
#define PySetupX64 Base + "-Python-Tkinter-Setup.exe"
#define FlSetupX64 Base + "-Flutter-Dart-Setup.exe"
#define PySetupArm64 Base + "-Python-Tkinter-windows-arm64-Setup.exe"
#define FlSetupArm64 Base + "-Flutter-Dart-windows-arm64-Setup.exe"
#define UiDir "..\installer_ui\build\windows\x64\runner\Release"
#define UiExe "sia_setup.exe"

#ifndef PyFilesX64
  #define PyFilesX64 "0"
#endif
#ifndef PyFilesArm64
  #define PyFilesArm64 "0"
#endif
#ifndef FlFilesX64
  #define FlFilesX64 "0"
#endif
#ifndef FlFilesArm64
  #define FlFilesArm64 "0"
#endif

; ARM64 Setups and the Setup window are optional (tests build without them).
#if FileExists(AddBackslash(SourcePath) + "..\dist\" + PySetupArm64)
  #define HavePyArm64
#endif
#if FileExists(AddBackslash(SourcePath) + "..\dist\" + FlSetupArm64)
  #define HaveFlArm64
#endif
#if FileExists(AddBackslash(SourcePath) + UiDir + "\" + UiExe)
  #define HaveUi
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
; The Setup has no folder and no uninstaller of its own: the two programs
; register themselves (and can be removed one by one).
AppId={{5C1A9E3D-2B47-4F80-9D6A-8E4B3C7F1A25}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppURL}
AppSupportURL={#AppURL}/issues
AppUpdatesURL={#AppURL}/releases
VersionInfoCompany={#AppPublisher}
VersionInfoDescription=Steam Idle Automation Setup (Windows x64 + ARM64)
VersionInfoVersion={#AppVersion}
CreateAppDir=no
Uninstallable=no
DisableProgramGroupPage=yes
DisableReadyPage=no
LicenseFile=..\LICENSE
OutputDir=..\dist
OutputBaseFilename={#Base}-Windows-Setup
SetupIconFile=..\assets\icon.ico
; The program Setups are already compressed: storing them again saves time.
Compression=lzma2/fast
SolidCompression=no
WizardStyle=modern
; x64compatible also covers Windows 11 on ARM; "or arm64" adds ARM PCs
; without x64 emulation (they get the native ARM64 programs anyway).
ArchitecturesAllowed=x64compatible or arm64
ArchitecturesInstallIn64BitMode=x64compatible or arm64
PrivilegesRequired=lowest
; No install-mode question before the Setup window: each program keeps the
; mode of its existing installation, a new one goes to the current user.
PrivilegesRequiredOverridesAllowed=commandline
ShowLanguageDialog=no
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
english.MemoArch=Build for this PC: %1
german.MemoArch=Ausführung für diesen PC: %1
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
Name: "python"; Description: "{cm:CompPython}"; Types: both
Name: "flutter"; Description: "{cm:CompFlutter}"; Types: both

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; Nothing is copied by Inno itself (dontcopy): the files are unpacked to the
; temp folder on demand (ExtractTemporaryFile) and deleted when Setup ends.
Source: "..\dist\{#PySetupX64}"; DestName: "python-x64-setup.exe"; Flags: dontcopy
Source: "..\dist\{#FlSetupX64}"; DestName: "flutter-x64-setup.exe"; Flags: dontcopy
#ifdef HavePyArm64
Source: "..\dist\{#PySetupArm64}"; DestName: "python-arm64-setup.exe"; Flags: dontcopy
#endif
#ifdef HaveFlArm64
Source: "..\dist\{#FlSetupArm64}"; DestName: "flutter-arm64-setup.exe"; Flags: dontcopy
#endif
#ifdef HaveUi
Source: "{#UiDir}\*"; DestDir: "{tmp}\ui"; Flags: dontcopy recursesubdirs
#endif

[Run]
Filename: "{code:InstalledExe|python}"; Description: "{cm:LaunchPython}"; Components: python; Check: ExeExists('python') and not RunsAlready('python'); Flags: nowait postinstall skipifsilent
Filename: "{code:InstalledExe|flutter}"; Description: "{cm:LaunchFlutter}"; Components: flutter; Check: ExeExists('flutter') and not RunsAlready('flutter'); Flags: nowait postinstall skipifsilent unchecked

#include "close_running.isi"

[Code]
const
  UninstallRoot = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\';
  UiDone = 0;
  UiCancelled = 10;

var
  InstallError: String;

{ ---------------------------------------------------------------------- }
{ Which build fits this PC                                                }
{ ---------------------------------------------------------------------- }

{ 'arm64' on a Windows ARM PC (when this Setup carries the ARM64 programs),
  otherwise 'x64'. }
function ArchOf(App: String): String;
begin
  Result := 'x64';
  if IsArm64 then begin
#ifdef HavePyArm64
    if App = 'python' then Result := 'arm64';
#endif
#ifdef HaveFlArm64
    if App = 'flutter' then Result := 'arm64';
#endif
  end;
end;

function MachineArch(): String;
begin
  if IsArm64 then Result := 'arm64' else Result := 'x64';
end;

function SubSetupName(App: String): String;
begin
  Result := App + '-' + ArchOf(App) + '-setup.exe';
end;

function FileCountOf(App: String): String;
begin
  if App = 'python' then begin
    if ArchOf(App) = 'arm64' then Result := '{#PyFilesArm64}' else Result := '{#PyFilesX64}';
  end else begin
    if ArchOf(App) = 'arm64' then Result := '{#FlFilesArm64}' else Result := '{#FlFilesX64}';
  end;
end;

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

function CloseExesOf(App: String): TArrayOfString;
begin
  if App = 'python' then
    Result := SiaSplit('{#PyExe},steam_worker_x64.exe')
  else
    Result := SiaSplit('{#FlutterExe},steam_worker.exe');
end;

{ v4.1.6: updated while it ran, it came back by itself: no "start" checkbox. }
function RunsAlready(App: String): Boolean;
var
  Dirs: TArrayOfString;
  Ok: Boolean;
begin
  SetArrayLength(Dirs, 1);
  Dirs[0] := SiaInstallDir(AppIdOf(App) + '_is1');
  Result := (Dirs[0] <> '') and (Trim(SiaFindPids(Dirs, CloseExesOf(App), Ok)) <> '');
end;

{ ---------------------------------------------------------------------- }
{ The animated Setup window                                                }
{ ---------------------------------------------------------------------- }

{ /SIASELFTEST=<file>: CI check. The Setup window is unpacked and started in
  test mode; it writes what it found into <file> and ends. }
function SelfTestTarget(): String;
var
  I: Integer;
  P: String;
begin
  Result := '';
  for I := 1 to ParamCount do begin
    P := ParamStr(I);
    if Pos('/SIASELFTEST=', Uppercase(P)) = 1 then
      Result := Copy(P, Length('/SIASELFTEST=') + 1, Length(P));
  end;
end;

#ifdef HaveUi
{ Unpacks the Setup window with all its sub folders. Returns its .exe or ''. }
function ExtractUi(): String;
var
  Pattern: String;
  Depth: Integer;
begin
  Result := '';
  Pattern := '{tmp}\ui\*';
  for Depth := 1 to 6 do begin
    try
      ExtractTemporaryFiles(Pattern);
    except
      { no files at this depth: fine }
    end;
    Pattern := Pattern + '\*';
  end;
  // Inno keeps the unexpanded destination below the tmp folder; accept both layouts.
  if FileExists(ExpandConstant('{tmp}\ui\{#UiExe}')) then
    Result := ExpandConstant('{tmp}\ui\{#UiExe}')
  else if FileExists(ExpandConstant('{tmp}\') + '{tmp}\ui\{#UiExe}') then
    Result := ExpandConstant('{tmp}\') + '{tmp}\ui\{#UiExe}';
  Log('Setup window: ' + Result);
end;

{ True when the Setup window ran (finished or cancelled by the user): then
  there is nothing left to do here. False: use the classic wizard. }
function RunSetupWindow(): Boolean;
var
  Exe, Params, Lang, Test: String;
  Code: Integer;
begin
  Result := False;
  try
    Exe := ExtractUi();
    if Exe = '' then exit;
    ExtractTemporaryFile(SubSetupName('python'));
    ExtractTemporaryFile(SubSetupName('flutter'));
    if ActiveLanguage = 'german' then Lang := 'de' else Lang := 'en';
    Params := '--payload "' + ExpandConstant('{tmp}') + '" --version {#AppVersion}' +
              ' --arch ' + MachineArch() + ' --lang ' + Lang +
              ' --py-files ' + FileCountOf('python') + ' --fl-files ' + FileCountOf('flutter');
    { the window finds python-setup.exe / flutter-setup.exe in the payload }
    FileCopy(ExpandConstant('{tmp}\') + SubSetupName('python'), ExpandConstant('{tmp}\python-setup.exe'), False);
    FileCopy(ExpandConstant('{tmp}\') + SubSetupName('flutter'), ExpandConstant('{tmp}\flutter-setup.exe'), False);
    Test := SelfTestTarget();
    if Test <> '' then Params := Params + ' --selftest';
    if (Test <> '') and (Pos('/SIAINSTALLTEST', Uppercase(GetCmdTail)) > 0) then Params := Params + ' --selftest-install';
    Log('Starting the Setup window: ' + Params);
    if not Exec(Exe, Params, ExtractFileDir(Exe), SW_SHOWNORMAL, ewWaitUntilTerminated, Code) then begin
      Log('Setup window could not be started: ' + SysErrorMessage(Code));
      exit;
    end;
    Log('Setup window ended with code ' + IntToStr(Code));
    if Test <> '' then
      FileCopy(ExpandConstant('{tmp}\selftest.json'), Test, False);
    Result := (Code = UiDone) or (Code = UiCancelled);
  except
    Log('Setup window failed: ' + GetExceptionMessage);
    Result := False;
  end;
end;
#endif

{ ---------------------------------------------------------------------- }
{ The classic wizard (fallback, and every silent run)                     }
{ ---------------------------------------------------------------------- }

{ Command line for a program Setup: silent, and in the same mode (all users /
  current user) as an existing installation, so an update never creates a
  second copy. A new installation follows the mode of this Setup. }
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
  if SiaHasParam('/SIACLOSE') then Result := Result + ' /SIACLOSE';
  Result := Result + ' /LOG="' + ExpandConstant('{%TEMP}') + '\SteamIdleAutomation-Combo-' + App + '.log"';
end;

function RunSub(App: String): Boolean;
var
  ResultCode: Integer;
  LogFile, FileName: String;
begin
  FileName := SubSetupName(App);
  WizardForm.StatusLabel.Caption := FmtMessage(CustomMessage('Installing'), [DisplayNameOf(App)]);
  WizardForm.FilenameLabel.Caption := '';
  ExtractTemporaryFile(FileName);
  Log('Running ' + FileName + ' ' + SubParams(App));
  { ShellExec instead of Exec: a program Setup that must raise its rights for
    an all-users installation can show the Windows UAC prompt. }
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
    if WizardIsComponentSelected('python') then RunSub('python');
    if WizardIsComponentSelected('flutter') then RunSub('flutter');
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
  Result := '      ' + DisplayNameOf(App) + ': ' + State + ' (' + Uppercase(ArchOf(App)) + ')';
  if Location <> '' then
    Result := Result + ' (' + CustomMessage('MemoFolder') + ': ' + RemoveBackslash(Location) + ')';
end;

function UpdateReadyMemo(Space, NewLine, MemoUserInfoInfo, MemoDirInfo, MemoTypeInfo,
  MemoComponentsInfo, MemoGroupInfo, MemoTasksInfo: String): String;
begin
  Result := CustomMessage('MemoTitle') + NewLine;
  if WizardIsComponentSelected('python') then Result := Result + MemoLine('python') + NewLine;
  if WizardIsComponentSelected('flutter') then Result := Result + MemoLine('flutter') + NewLine;
  Result := Result + NewLine + FmtMessage(CustomMessage('MemoArch'), [Uppercase(MachineArch())]);
  Result := Result + NewLine + CustomMessage('MemoSeparate');
  if MemoTasksInfo <> '' then
    Result := Result + NewLine + NewLine + MemoTasksInfo;
end;

{ Before anything is shown: the animated Setup window when possible. Else
  (or when silent): is one of the installed programs running? Offer to
  close it (the program Setups would otherwise have to do it without asking). }
<event('InitializeSetup')>
function ComboInitializeSetup: Boolean;
var
  Dirs: TArrayOfString;
begin
#ifdef HaveUi
  if not WizardSilent then
    if RunSetupWindow() then begin
      { All done in the Setup window: end here without the classic wizard. }
      Result := False;
      exit;
    end;
#endif
  SetArrayLength(Dirs, 2);
  Dirs[0] := SiaInstallDir('{#PyAppId}_is1');
  Dirs[1] := SiaInstallDir('{#FlutterAppId}_is1');
  { v4.1.6: a program that can be updated while it runs is left to its own Setup }
  if SiaLiveWindow(Dirs[0], CloseExesOf('python')) <> '' then Dirs[0] := '';
  if SiaLiveWindow(Dirs[1], CloseExesOf('flutter')) <> '' then Dirs[1] := '';
  Result := SiaAskAndClose('Steam Idle Automation', Dirs,
                           SiaSplit('{#PyExe},{#FlutterExe},steam_worker.exe,steam_worker_x64.exe'), not WizardSilent);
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

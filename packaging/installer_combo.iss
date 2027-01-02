; Inno Setup script for the Steam Idle Automation Windows Setup (v1.2.4).
;
; ONE Setup for Windows: both architectures (x64 and ARM64) in one file. It
; picks the build that fits this PC by itself. It does not install anything
; itself: it carries the normal Setups of the program and runs the right one
; silently. So the program keeps its name, folder, Start menu entry, uninstaller
; and update check - exactly as if its own Setup had been run. Started again
; later, it updates the installed program in place. (Until v2.2.8 it also
; carried the Flutter program for the PC; an installed one is left alone.)
;
; The look: a separate, animated Setup window (Flutter, packaging/installer_ui/) is
; unpacked to the temp folder and started. It shows what is installed, what
; gets updated (from which version to which), runs the program Setup and
; shows their progress live. When that window cannot start (for example on an
; old Windows 10 on ARM, which cannot run x64 programs) this Setup falls back
; to the classic Inno Setup wizard below, which does the same job. Silent
; runs (/VERYSILENT, used by tests and scripts) always use the classic path.
;
; Compile (the program Setups must already be in ..\dist, the Setup window in
; installer_ui\build\windows\x64\runner\Release):
;   iscc /DAppVersion=1.2.4 packaging\installer_combo.iss
; Optional: /DPyFilesX64=N /DPyFilesArm64=N
; (number of program files, for the percentage on the Installing page).

#ifndef AppVersion
  #define AppVersion "0.5.8"
#endif
#define Base "SteamIdleAutomation-v" + AppVersion
#define PySetupX64 Base + "-Setup.exe"
#define PySetupArm64 Base + "-windows-arm64-Setup.exe"
#define UiDir "installer_ui\build\windows\x64\runner\Release"
#define UiExe "sia_setup.exe"

#ifndef PyFilesX64
  #define PyFilesX64 "0"
#endif
#ifndef PyFilesArm64
  #define PyFilesArm64 "0"
#endif

; ARM64 Setups and the Setup window are optional (tests build without them).
#if FileExists(AddBackslash(SourcePath) + "..\dist\" + PySetupArm64)
  #define HavePyArm64
#endif
#if FileExists(AddBackslash(SourcePath) + UiDir + "\" + UiExe)
  #define HaveUi
#endif

#define AppName "Steam Idle Automation"
#define AppPublisher "Rheinwolf"
#define AppURL "https://github.com/Rheinwolf/steam-idle-automation"

; Must match packaging\installer.iss (tests\test_combo_installer.py checks this).
#define PyAppId "{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}"
#define PyExe "SteamIdleAutomation.exe"
#define LanguageKey PyAppId + "_is1"

[Setup]
; The Setup has no folder and no uninstaller of its own: the program registers itself.
AppId={{5C1A9E3D-2B47-4F80-9D6A-8E4B3C7F1A25}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppURL}
AppSupportURL={#AppURL}/blob/main/SUPPORT.md
AppUpdatesURL={#AppURL}/releases
VersionInfoCompany={#AppPublisher}
VersionInfoDescription=Steam Idle Automation Setup (Windows x64 + ARM64)
VersionInfoVersion={#AppVersion}
CreateAppDir=no
Uninstallable=no
DisableProgramGroupPage=yes
DisableReadyPage=no
; v4.1.9: source code MIT, finished program GPLv3; the full texts are in {app}\licenses
LicenseFile=setup_license.txt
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
; No install-mode question before the Setup window: an update keeps the mode of
; the existing installation, a new one goes to the current user.
PrivilegesRequiredOverridesAllowed=commandline
ShowLanguageDialog=no
CloseApplications=no

; Every language of the program (v3.6.3), written by languages.py
#include "setup_texts.isi"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; Nothing is copied by Inno itself (dontcopy): the files are unpacked to the
; temp folder on demand (ExtractTemporaryFile) and deleted when Setup ends.
Source: "..\dist\{#PySetupX64}"; DestName: "python-x64-setup.exe"; Flags: dontcopy
#ifdef HavePyArm64
Source: "..\dist\{#PySetupArm64}"; DestName: "python-arm64-setup.exe"; Flags: dontcopy
#endif
#ifdef HaveUi
Source: "{#UiDir}\*"; DestDir: "{tmp}\ui"; Flags: dontcopy recursesubdirs
#endif

[Run]
Filename: "{code:InstalledExe}"; Description: "{cm:LaunchPython}"; Check: ExeExists and not RunsAlready; Flags: nowait postinstall skipifsilent

#include "close_running.isi"
#include "languages.isi"
#include "language_page.isi"
#include "risk_page.isi"

[Code]
const
  UninstallRoot = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\';
  UiDone = 0;
  UiFailed = 3;
  UiCancelled = 10;

var
  InstallError: String;
  InstallCode: Integer;  { 0 = the program is installed, else the exit code of this Setup }

{ ---------------------------------------------------------------------- }
{ Which build fits this PC                                                }
{ ---------------------------------------------------------------------- }

{ 'arm64' on a Windows ARM PC (when this Setup carries the ARM64 program),
  otherwise 'x64'. }
function BuildArch(): String;
begin
  Result := 'x64';
#ifdef HavePyArm64
  if IsArm64 then Result := 'arm64';
#endif
end;

function MachineArch(): String;
begin
  if IsArm64 then Result := 'arm64' else Result := 'x64';
end;

function SubSetupName(): String;
begin
  Result := 'python-' + BuildArch() + '-setup.exe';
end;

function FileCount(): String;
begin
  if BuildArch() = 'arm64' then Result := '{#PyFilesArm64}' else Result := '{#PyFilesX64}';
end;

{ Where an existing installation is registered: 'admin' (all users),
  'user' (current user) or '' (not installed). }
function FindInstall(var Location, Version: String): String;
var
  Key: String;
begin
  Result := '';
  Location := '';
  Version := '';
  Key := UninstallRoot + '{#PyAppId}_is1';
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

function InstalledExe(Param: String): String;
var
  Location, Version: String;
begin
  Result := '';
  if FindInstall(Location, Version) <> '' then
    Result := AddBackslash(Location) + '{#PyExe}';
end;

function ExeExists(): Boolean;
var
  Exe: String;
begin
  Exe := InstalledExe('');
  Result := (Exe <> '') and FileExists(Exe);
end;

function CloseExes(): TArrayOfString;
begin
  Result := SiaSplit('{#PyExe},steam_worker_x64.exe');
end;

{ v1.7.3: updated while it ran, it came back by itself: no "start" checkbox. }
function RunsAlready(): Boolean;
var
  Dirs: TArrayOfString;
  Ok: Boolean;
begin
  SetArrayLength(Dirs, 1);
  Dirs[0] := SiaInstallDir('{#PyAppId}_is1');
  Result := (Dirs[0] <> '') and (Trim(SiaFindPids(Dirs, CloseExes(), Ok)) <> '');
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
    ExtractTemporaryFile(SubSetupName());
    { Inno Setup knows one Chinese for all, our list knows Hong Kong too. /LANG= has the last word. }
    Lang := LanguageOfWindows();
    if (Lang = '') or (ExpandConstant('{param:LANG|}') <> '') then Lang := CustomMessage('SetupCode');
    Params := '--payload "' + ExpandConstant('{tmp}') + '" --version {#AppVersion}' +
              ' --arch ' + MachineArch() + ' --lang ' + Lang +
              ' --py-files ' + FileCount() + ' --languages "' + LanguageList() + '"';
    { the window finds python-setup.exe in the payload }
    FileCopy(ExpandConstant('{tmp}\') + SubSetupName(), ExpandConstant('{tmp}\python-setup.exe'), False);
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
    Result := (Code = UiDone) or (Code = UiCancelled) or (Code = UiFailed);
  except
    Log('Setup window failed: ' + GetExceptionMessage);
    Result := False;
  end;
end;
#endif

{ ---------------------------------------------------------------------- }
{ The classic wizard (fallback, and every silent run)                     }
{ ---------------------------------------------------------------------- }

{ /TASKS= or /MERGETASKS=: whoever started this Setup says what is wanted. }
function TasksGiven(): Boolean;
var
  I: Integer;
  P: String;
begin
  Result := False;
  for I := 1 to ParamCount do begin
    P := Uppercase(ParamStr(I));
    if (Pos('/TASKS=', P) = 1) or (Pos('/MERGETASKS=', P) = 1) then Result := True;
  end;
end;

{ v3.6.8: a silent run shows no checkbox, so the desktop stays as it is: a shortcut
  there is kept, one the user has deleted does not come back. Mode: only the desktop
  the program Setup writes to counts. The second name: until v2.6.9. }
function WantsDesktopIcon(const Mode: String): Boolean;
var
  Desktop: String;
begin
  if (not WizardSilent) or TasksGiven() then begin
    Result := WizardIsTaskSelected('desktopicon');
    exit;
  end;
  if Mode = 'admin' then
    Desktop := ExpandConstant('{commondesktop}\')
  else
    Desktop := ExpandConstant('{userdesktop}\');
  Result := FileExists(Desktop + 'Steam Idle Automation.lnk') or
            FileExists(Desktop + 'Steam Idle Automation (Python-Tkinter).lnk');
end;

{ Command line for the program Setup: silent, and in the same mode (all users /
  current user) as an existing installation, so an update never creates a
  second copy. A new installation follows the mode of this Setup. }
function SubParams(): String;
var
  Location, Version, Mode: String;
begin
  Result := '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP- /CLOSEAPPLICATIONS /NORESTARTAPPLICATIONS';
  Mode := FindInstall(Location, Version);
  if Mode = '' then begin
    if IsAdminInstallMode then Mode := 'admin' else Mode := 'user';
  end;
  if Mode = 'admin' then
    Result := Result + ' /ALLUSERS'
  else
    Result := Result + ' /CURRENTUSER';
  { Ticked: create/keep the shortcut. Unticked: remove it on an update. }
  if WantsDesktopIcon(Mode) then
    Result := Result + ' /MERGETASKS="desktopicon"'
  else
    Result := Result + ' /MERGETASKS="!desktopicon"';
  { silent and nothing said: the program Setup finds out by itself }
  if (not WizardSilent) or (LanguageParam() <> '') then
    Result := Result + ' /SIALANGS=' + LanguageList();
  if SiaHasParam('/SIACLOSE') then Result := Result + ' /SIACLOSE';
  Result := Result + ' /LOG="' + ExpandConstant('{%TEMP}') + '\SteamIdleAutomation-Combo-python.log"';
end;

procedure RunSub();
var
  ResultCode: Integer;
  Ok: Boolean;
  LogFile, FileName: String;
begin
  FileName := SubSetupName();
  WizardForm.StatusLabel.Caption := FmtMessage(CustomMessage('Installing'), ['{#AppName}']);
  WizardForm.FilenameLabel.Caption := '';
  ExtractTemporaryFile(FileName);
  Log('Running ' + FileName + ' ' + SubParams());
  { ShellExec instead of Exec: a program Setup that must raise its rights for
    an all-users installation can show the Windows UAC prompt. }
  if not ShellExec('', ExpandConstant('{tmp}\') + FileName, SubParams(), '',
                   SW_SHOWNORMAL, ewWaitUntilTerminated, ResultCode) then
    Ok := False
  else
    Ok := (ResultCode = 0);
  if Ok then
    InstallCode := 0
  else begin
    if ResultCode <> 0 then InstallCode := ResultCode;
    LogFile := ExpandConstant('{%TEMP}') + '\SteamIdleAutomation-Combo-python.log';
    InstallError := FmtMessage(CustomMessage('Failed'), ['{#AppName}', IntToStr(ResultCode), LogFile]);
  end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then begin
    InstallError := '';
    InstallCode := 1;  { until it has worked, whatever stops RunSub }
    RunSub();
    if InstallError <> '' then
      SuppressibleMsgBox(InstallError, mbError, MB_OK, IDOK);
  end;
end;

{ v3.6.8: this Setup itself always gets to its end. Scripts and winget only see the
  exit code, so it is the one of the program Setup when that has failed. }
function GetCustomSetupExitCode: Integer;
begin
  Result := InstallCode;
end;

{ Ready page: a new installation or an update, and from which version to which. }
function MemoLine(): String;
var
  Location, Version, State: String;
begin
  if FindInstall(Location, Version) = '' then
    State := CustomMessage('MemoNew')
  else if Version = '{#AppVersion}' then
    State := FmtMessage(CustomMessage('MemoSame'), [Version])
  else
    State := FmtMessage(CustomMessage('MemoUpdate'), [Version, '{#AppVersion}']);
  Result := '      ' + '{#AppName}: ' + State + ' (' + Uppercase(BuildArch()) + ')';
  if Location <> '' then
    Result := Result + ' (' + CustomMessage('MemoFolder') + ': ' + RemoveBackslash(Location) + ')';
end;

function UpdateReadyMemo(Space, NewLine, MemoUserInfoInfo, MemoDirInfo, MemoTypeInfo,
  MemoComponentsInfo, MemoGroupInfo, MemoTasksInfo: String): String;
begin
  Result := CustomMessage('MemoTitle') + NewLine + MemoLine() + NewLine;
  Result := Result + NewLine + FmtMessage(CustomMessage('MemoArch'), [Uppercase(MachineArch())]);
  Result := Result + NewLine + NewLine + LanguageMemo();
  if MemoTasksInfo <> '' then
    Result := Result + NewLine + NewLine + MemoTasksInfo;
end;

{ Before anything is shown: the animated Setup window when possible. Else
  (or when silent): is the installed program running? Offer to close it
  (the program Setup would otherwise have to do it without asking). }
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
  SetArrayLength(Dirs, 1);
  Dirs[0] := SiaInstallDir('{#PyAppId}_is1');
  { v1.7.3: a program that can be updated while it runs is left to its own Setup }
  if SiaLiveWindow(Dirs[0], CloseExes()) <> '' then Dirs[0] := '';
  Result := SiaAskAndClose('Steam Idle Automation', Dirs, CloseExes(), not WizardSilent);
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
  { the second name: until v2.6.9 }
  if ShortcutOnDesktop('Steam Idle Automation') or ShortcutOnDesktop('Steam Idle Automation (Python-Tkinter)') then
    WizardSelectTasks('desktopicon');
end;

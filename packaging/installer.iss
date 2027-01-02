; Inno Setup script for Steam Idle Automation – Python/Tkinter edition (Windows Installer)
; Compile with: iscc /DAppVersion=0.1.0 packaging\installer.iss

; /DDesignAlpha builds the "Design Alpha" look (design.isi, needs Inno Setup 6.7+).
#ifdef DesignAlpha
  #define DesignSuffix "-Design-Alpha"
  ; every copied file is written to the live list on the Installing page
  #define DesignFileHook "; AfterInstall: DesignFileCopied"
#else
  #define DesignSuffix ""
  #define DesignFileHook ""
#endif

; /DArm64 builds the native Windows ARM64 Setup (window ARM64, Steam helper x64).
#ifdef Arm64
  #define ArchTag "-windows-arm64"
  #define ArchAllowed "arm64"
#else
  #define ArchTag ""
  #define ArchAllowed "x64compatible"
#endif

#ifndef AppVersion
  #define AppVersion "0.1.0"
#endif

; Shown in "Apps & Features" and in the setup wizard.
#define AppName "Steam Idle Automation"
; The one shortcut in the Start menu and the one on the desktop.
#define ShortName AppName
; Name of the shortcuts until v2.6.9 and of the program folder until v2.7.0. Installations keep
; that folder: the update task and the taskbar know the program by its path (src/steam_idle/start_menu.py).
#define OldName "Steam Idle Automation (Python-Tkinter)"
#define AppExeName "SteamIdleAutomation.exe"
#define AppPublisher "Rheinwolf"
; Closed before an update when they run from the installed folder (close_running.isi).
; steam_worker_x64.exe only exists in the Windows ARM64 build (x64 Steam helper).
#define CloseExes "SteamIdleAutomation.exe,steam_worker_x64.exe"
#define UninstallKey "{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}_is1"
; v3.6.0: one file per language, the Setup asks which ones (language_page.isi)
#define LanguageKey UninstallKey
#define LanguageFiles
#define AppURL "https://github.com/Rheinwolf/steam-idle-automation"

[Setup]
; Own AppId since v0.5.2, so an installed Flutter edition (until v2.2.8)
; and this program never overwrite each other (same folder, same shortcut).
AppId={{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppURL}
AppSupportURL={#AppURL}/blob/main/SUPPORT.md
AppUpdatesURL={#AppURL}/releases
; Only for a new installation (v2.7.1); an update stays in its folder (UsePreviousAppDir).
DefaultDirName={code:NewProgramDir}
; v2.7.0: one shortcut right in the Start menu, no folder of its own. Uninstalling: "Installed apps".
DefaultGroupName={#ShortName}
UsePreviousGroup=no
DisableProgramGroupPage=yes
; v4.1.9: source code MIT, finished program GPLv3; the full texts are in {app}\licenses
LicenseFile=setup_license.txt
OutputDir=..\dist
OutputBaseFilename=SteamIdleAutomation-v{#AppVersion}{#ArchTag}-Setup{#DesignSuffix}
SetupIconFile=..\assets\icon.ico
UninstallDisplayIcon={app}\{#AppExeName}
Compression=lzma2/ultra64
SolidCompression=yes
; WizardStyle comes from design.isi (classic or "Design Alpha").
ArchitecturesAllowed={#ArchAllowed}
ArchitecturesInstallIn64BitMode={#ArchAllowed}
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog commandline
CloseApplications=yes
; Also the updater: an existing installation is found and updated in place
; (same folder, same install mode); see update_mode.isi.
UsePreviousAppDir=yes
UsePreviousTasks=yes
UsePreviousPrivileges=yes
; v3.6.3: before it, only English and German were there to be remembered
UsePreviousLanguage=no
RestartApplications=no

; Every language of the program (v3.6.3), written by languages.py
#include "setup_texts.isi"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "..\dist\SteamIdleAutomation\*"; DestDir: "{app}"; Excludes: "\languages\*"; Flags: ignoreversion recursesubdirs createallsubdirs{#DesignFileHook}
Source: "..\dist\installed.flag"; DestDir: "{app}"; Flags: ignoreversion{#DesignFileHook}

[InstallDelete]
; Shortcuts of v0.5.2 and older used the name "Steam Idle Automation (Python)".
Type: filesandordirs; Name: "{autoprograms}\Steam Idle Automation (Python)"
Type: files; Name: "{autodesktop}\Steam Idle Automation (Python).lnk"
; v2.7.3 to v2.6.9: a Start menu folder with two entries.
Type: files; Name: "{autoprograms}\{#OldName}\*{#OldName}*.lnk"
Type: dirifempty; Name: "{autoprograms}\{#OldName}"
Type: files; Name: "{autodesktop}\{#OldName}.lnk"

; Tk of the classic window (until v2.2.7), nothing loads it any more.
Type: filesandordirs; Name: "{app}\_internal\_tcl_data"
Type: filesandordirs; Name: "{app}\_internal\_tk_data"
Type: files; Name: "{app}\_internal\_tkinter.pyd"

[Icons]
Name: "{autoprograms}\{#ShortName}"; Filename: "{app}\{#AppExeName}"
Name: "{autodesktop}\{#ShortName}"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(AppName, '&', '&&')}}"; Check: not SiaWasLive; Flags: nowait postinstall skipifsilent

; v1.7.7: the permission to update without a question of Windows (update_permission.*)
[UninstallRun]
Filename: "{sys}\schtasks.exe"; Parameters: "/Delete /TN ""\Steam Idle Automation\Update Python"" /F"; Check: IsAdminInstallMode; Flags: runhidden; RunOnceId: "UpdateTask"

[UninstallDelete]
Type: files; Name: "{app}\.sia-update-result.json"
Type: files; Name: "{app}\installed.flag"

#include "update_mode.isi"
#include "design.isi"

[Code]
{ v2.7.1: "Steam Idle Automation", without "Python". The Flutter program (until v2.2.8) used that
  folder and has an .exe of the same name: where it is still installed, take another one. }
function NewProgramDir(Param: String): String;
begin
  Result := ExpandConstant('{autopf}\{#ShortName}');
  if FileExists(Result + '\{#AppExeName}') then
    Result := Result + ' (Desktop)';
end;

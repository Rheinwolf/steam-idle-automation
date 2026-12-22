; Inno Setup script for Steam Idle Automation – Flutter + Dart Edition (Windows x64 Installer)
; Compile with: iscc /DAppVersion=2.2.0 packaging\installer_flutter.iss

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
  #define BuildArch "arm64"
#else
  #define ArchTag ""
  #define ArchAllowed "x64compatible"
  #define BuildArch "x64"
#endif

#ifndef AppVersion
  #define AppVersion "2.2.0"
#endif

; Shown in "Apps & Features" and in the setup wizard.
#define AppName "Steam Idle Automation (Flutter/Dart)"
; Windows does not allow "/" in file names: shortcuts and the Start menu folder use "-".
#define ShortName "Steam Idle Automation (Flutter-Dart)"
#define DirName "Steam Idle Automation"
#define AppExeName "steam_idle_preview.exe"
#define AppPublisher "Rheinwolf"
; Closed before an update when they run from the installed folder (close_running.isi).
#define CloseExes "steam_idle_preview.exe,steam_worker.exe"
#define UninstallKey "{7E84A2F3-4C19-4C87-A923-9E2E5F3D7A01}_is1"
#define AppURL "https://github.com/Rheinwolf/steam-idle-automation"

[Setup]
; Keeps the original AppId: the Flutter edition is the main app and updates
; the existing installation in place. The Python edition has its own AppId.
AppId={{7E84A2F3-4C19-4C87-A923-9E2E5F3D7A01}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppURL}
AppSupportURL={#AppURL}/issues
AppUpdatesURL={#AppURL}/releases
DefaultDirName={autopf}\{#DirName}
DefaultGroupName={#ShortName}
; Put the shortcuts under the new name even when updating an older installation.
UsePreviousGroup=no
AllowNoIcons=yes
LicenseFile=..\LICENSE
OutputDir=..\dist
OutputBaseFilename=SteamIdleAutomation-v{#AppVersion}-Flutter-Dart{#ArchTag}-Setup{#DesignSuffix}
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
RestartApplications=no

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "german"; MessagesFile: "compiler:Languages\German.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "..\flutter_preview\build\windows\{#BuildArch}\runner\Release\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs{#DesignFileHook}

[InstallDelete]
; Shortcuts of v2.7.2 and older used the name "Steam Idle Automation (Flutter)".
Type: filesandordirs; Name: "{autoprograms}\Steam Idle Automation (Flutter)"
Type: files; Name: "{autodesktop}\Steam Idle Automation (Flutter).lnk"
; Older setups shared this AppId and folder with the Python edition: remove its
; leftovers so only the Flutter app remains here.
Type: files; Name: "{app}\SteamIdleAutomation.exe"
Type: files; Name: "{app}\installed.flag"
Type: filesandordirs; Name: "{app}\_internal"
Type: files; Name: "{group}\Steam Idle Automation.lnk"
Type: files; Name: "{autodesktop}\Steam Idle Automation.lnk"

[Icons]
Name: "{group}\{#ShortName}"; Filename: "{app}\{#AppExeName}"
Name: "{group}\{cm:UninstallProgram,{#ShortName}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#ShortName}"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(AppName, '&', '&&')}}"; Check: not SiaWasLive; Flags: nowait postinstall skipifsilent

; v4.2.0: the permission to update without a question of Windows (update_permission.*)
[UninstallRun]
Filename: "{sys}\schtasks.exe"; Parameters: "/Delete /TN ""\Steam Idle Automation\Update Flutter"" /F"; Check: IsAdminInstallMode; Flags: runhidden; RunOnceId: "UpdateTask"

[UninstallDelete]
Type: files; Name: "{app}\.sia-update-result.json"

#include "update_mode.isi"
#include "design.isi"

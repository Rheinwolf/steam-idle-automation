; Inno Setup script for Steam Idle Automation – Flutter + Dart Edition (Windows x64 Installer)
; Compile with: iscc /DAppVersion=2.2.0 packaging\installer_flutter.iss

#ifndef AppVersion
  #define AppVersion "2.2.0"
#endif

#define AppName "Steam Idle Automation (Flutter)"
#define DirName "Steam Idle Automation"
#define AppExeName "steam_idle_preview.exe"
#define AppPublisher "Rheinwolf"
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
DefaultGroupName={#AppName}
AllowNoIcons=yes
LicenseFile=..\LICENSE
OutputDir=..\dist
OutputBaseFilename=SteamIdleAutomation-v{#AppVersion}-Flutter-Setup
SetupIconFile=..\assets\icon.ico
UninstallDisplayIcon={app}\{#AppExeName}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
CloseApplications=yes
RestartApplications=no

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "german"; MessagesFile: "compiler:Languages\German.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "..\flutter_preview\build\windows\x64\runner\Release\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[InstallDelete]
; Older setups shared this AppId and folder with the Python edition: remove its
; leftovers so only the Flutter app remains here.
Type: files; Name: "{app}\SteamIdleAutomation.exe"
Type: files; Name: "{app}\installed.flag"
Type: filesandordirs; Name: "{app}\_internal"
Type: files; Name: "{group}\Steam Idle Automation.lnk"
Type: files; Name: "{autodesktop}\Steam Idle Automation.lnk"

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExeName}"
Name: "{group}\{cm:UninstallProgram,{#AppName}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(AppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

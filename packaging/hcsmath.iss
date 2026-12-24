; HCSMath Research Engine — Windows installer (Inno Setup 6)
; Build the EXE first (scripts/build_packaging.ps1), then normalize input
; timestamps and compile (the script does both automatically):
;   python scripts/normalize_inno_inputs.py --root . --epoch <SOURCE_DATE_EPOCH>
;   ISCC.exe packaging\hcsmath.iss
; Output: dist-installer\HCSMath-Setup.exe
; Q-V17-59: Inno includes input mtimes in compressed setup data. Do not invoke
; bare ISCC on freshly built inputs when byte-reproducibility is required.

#define MyAppName "HCSMath Research Engine"
; Version comes from the repo VERSION file: build_packaging.ps1 and CI pass
; /DMyAppVersion=<VERSION>. The #ifndef fallback only guards bare local runs.
#ifndef MyAppVersion
  #define MyAppVersion "0.0.0-dev"
#endif
#define MyAppExeName "HCSMath.exe"

[Setup]
AppId={{8E7B4C21-5F3A-4D2E-9B77-A1C5A77B0001}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher=TimFromHCS / HCSMEDIA
AppPublisherURL=https://github.com/timfromhcs/HCSMath-Research-Engine
DefaultDirName={autopf}\HCSMath
DefaultGroupName=HCSMath
LicenseFile=..\LICENSE
OutputDir=..\dist-installer
OutputBaseFilename=HCSMath-Setup
SetupIconFile=hcsmath.ico
Compression=lzma2
SolidCompression=yes
PrivilegesRequired=lowest
CloseApplications=yes
AppMutex=HCSMathResearchEngineMutex
UninstallDisplayIcon={app}\{#MyAppExeName}
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "de"; MessagesFile: "compiler:Languages\German.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts:"

[Files]
Source: "..\dist-exe\HCSMath.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\LICENSE"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\HCSMath"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\Uninstall HCSMath"; Filename: "{uninstallexe}"
Name: "{autodesktop}\HCSMath"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch HCSMath GUI (local server + browser UI)"; Flags: nowait postinstall skipifsilent

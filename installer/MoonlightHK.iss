#ifndef AppVersion
  #error AppVersion must be supplied by the build script
#endif
#ifndef AppOrderingVersion
  #error AppOrderingVersion must be supplied by the build script
#endif
#ifndef PayloadDir
  #error PayloadDir must be supplied by the build script
#endif
#ifndef OutputPath
  #error OutputPath must be supplied by the build script
#endif

[Setup]
; Stable and independent of the original Moonlight MSI.
AppId={{D94A39A7-121D-44E0-A0AA-B203FC506DE8}
AppName=MoonlightHK
AppVersion={#AppVersion}
AppPublisher=Huyuka-Online
AppPublisherURL=https://github.com/Huyuka-Online/MoonlightHK
AppUpdatesURL=https://github.com/Huyuka-Online/MoonlightHK/releases
AppSupportURL=https://github.com/Huyuka-Online/MoonlightHK/issues
DefaultDirName={localappdata}\Programs\MoonlightHK
DefaultGroupName=MoonlightHK
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
DisableProgramGroupPage=yes
UsePreviousAppDir=yes
CloseApplications=yes
RestartApplications=no
UninstallDisplayIcon={app}\Moonlight.exe
SetupIconFile=..\upstream\app\moonlighthk.ico
OutputDir={#OutputPath}
OutputBaseFilename=MoonlightHK-{#AppVersion}-Windows-x64-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
LicenseFile=..\LICENSE
VersionInfoVersion={#AppOrderingVersion}
VersionInfoTextVersion={#AppVersion}
VersionInfoDescription=MoonlightHK Windows x64 Installer
VersionInfoCompany=Huyuka-Online

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; Flags: unchecked

[Files]
Source: "{#PayloadDir}\*"; DestDir: "{app}"; Excludes: "portable.dat,portable.dat.inactive,Run-Preview.cmd"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "installed.dat"; DestDir: "{app}"; DestName: "moonlighthk-installed.dat"; Flags: ignoreversion

[Icons]
Name: "{userprograms}\MoonlightHK\MoonlightHK"; Filename: "{app}\Moonlight.exe"; WorkingDir: "{app}"
Name: "{userdesktop}\MoonlightHK"; Filename: "{app}\Moonlight.exe"; WorkingDir: "{app}"; Tasks: desktopicon

[Run]
Filename: "{app}\Moonlight.exe"; WorkingDir: "{app}"; Description: "Launch MoonlightHK"; Flags: nowait postinstall skipifsilent

[Code]
function PrepareToInstall(var NeedsRestart: Boolean): String;
begin
  Result := '';
  { Never turn an arbitrary Moonlight or portable installation into ours. }
  if FileExists(ExpandConstant('{app}\portable.dat')) or
     (FileExists(ExpandConstant('{app}\Moonlight.exe')) and
      not FileExists(ExpandConstant('{app}\moonlighthk-installed.dat'))) then
    Result := 'Choose a separate MoonlightHK installation folder. Do not install over Moonlight or a portable copy.';
end;

; Generado por tools/build_installer.py - no editar a mano
#define AppName "Aprende código"
#define AppVer "1.0"
#define PyW "{app}\runtime\python\pythonw.exe"
[Setup]
AppId={{6F3A7C52-2B1E-4D0A-9C47-B1150B5AC0DE}
AppName={#AppName}
AppVersion={#AppVer}
AppPublisher=Bilsop Solutions
DefaultDirName={localappdata}\Programs\BilsopAprendeCodigo
DefaultGroupName={#AppName}
PrivilegesRequired=lowest
OutputDir=C:\Users\ASUS\Desktop\Trabajos Bilsop\aprende-codigo\dist
OutputBaseFilename=AprendeCodigo-Bilsop-Setup-1.0
SetupIconFile=C:\Users\ASUS\Desktop\Trabajos Bilsop\aprende-codigo\installer\bilsop.ico
UninstallDisplayIcon={app}\bilsop.ico
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
DisableProgramGroupPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"
[Tasks]
Name: "desktopicon"; Description: "Crear un acceso directo en el escritorio"; Flags: unchecked
[Files]
Source: "C:\Users\ASUS\Desktop\Trabajos Bilsop\aprende-codigo\build\stage\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
[Icons]
Name: "{userprograms}\{#AppName}"; Filename: "{#PyW}"; Parameters: """{app}\launcher.py"""; WorkingDir: "{app}"; IconFilename: "{app}\bilsop.ico"
Name: "{userprograms}\Cerrar {#AppName}"; Filename: "{#PyW}"; Parameters: """{app}\launcher.py"" --stop"; WorkingDir: "{app}"; IconFilename: "{app}\bilsop.ico"
Name: "{userdesktop}\{#AppName}"; Filename: "{#PyW}"; Parameters: """{app}\launcher.py"""; WorkingDir: "{app}"; IconFilename: "{app}\bilsop.ico"; Tasks: desktopicon
[Run]
Filename: "{#PyW}"; Parameters: """{app}\launcher.py"""; WorkingDir: "{app}"; Description: "Abrir Aprende código"; Flags: nowait postinstall skipifsilent
[UninstallRun]
Filename: "{#PyW}"; Parameters: """{app}\launcher.py"" --stop"; WorkingDir: "{app}"; Flags: runhidden; RunOnceId: "StopServer"
[UninstallDelete]
Type: filesandordirs; Name: "{app}"
[Code]
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var Data: String;
begin
  if CurUninstallStep = usPostUninstall then begin
    Data := ExpandConstant('{localappdata}\BilsopAprendeCodigo');
    if DirExists(Data) and (not UninstallSilent) then
      if MsgBox('¿Quieres borrar también tu progreso y las herramientas descargadas (Java, .NET, Go, Ruby, PHP)?' + #13#10 + Data + #13#10#13#10 + 'Si dices que No, se conservan por si vuelves a instalar.', mbConfirmation, MB_YESNO or MB_DEFBUTTON2) = IDYES then
        DelTree(Data, True, True, True);
  end;
end;

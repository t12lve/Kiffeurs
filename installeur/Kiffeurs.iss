; Installeur Windows de Kiffeurs (Inno Setup 6), sur le modele de celui de ShutterSix. Lance par outils/empaqueter.py.
; Le dossier du lanceur ne recoit que packages\kiffeurs. L'app, le guide et la desinstallation vont dans {#Chez}.
#ifndef Version
  #define Version "0.0.0"
#endif
#define Chez "{autopf}\Kiffeurs"
#define Tip "https://streamlabs.com/t12lve/tip"

[Setup]
AppId={{5B1E6C0D-9A37-4C58-8E21-C1FF3E0A5D29}
AppName=Kiffeurs
AppVersion={#Version}
AppVerName=Kiffeurs v{#Version}
AppPublisher=t12lve
DefaultDirName={code:DossierTrouve}
DirExistsWarning=no
; on demande toujours le dossier : un joueur peut avoir plusieurs lanceurs
DisableDirPage=no
DisableProgramGroupPage=yes
DisableWelcomePage=no
LicenseFile=..\companion\LICENSE
SetupIconFile=..\companion\app\icons\icon.ico
UninstallFilesDir={#Chez}
UninstallDisplayName=Kiffeurs
UninstallDisplayIcon={#Chez}\Kiffeurs.ico
OutputDir=..\dist
OutputBaseFilename=Kiffeurs-Setup-v{#Version}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern dark
WizardImageFile=images\cote.bmp,images\cote@2x.bmp
WizardSmallImageFile=images\petit.bmp,images\petit@2x.bmp
WizardImageBackColor=#16181B
WizardSmallImageBackColor=#16181B
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
; l'app compagnon doit etre fermee, a l'installation comme au retrait
AppMutex=com.kiffeurs.companion-sim

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"

[CustomMessages]
en.TypeFull=Full installation (recommended)
fr.TypeFull=Installation complète (recommandée)
en.TypeMod=The mod only
fr.TypeMod=Le mod seul
en.TypeCustom=Custom installation
fr.TypeCustom=Installation personnalisée
en.CompMod=Kiffeurs, the mod (drawer in the game, 29 jewels)
fr.CompMod=Kiffeurs, le mod (tiroir dans le jeu, 29 bijoux)
en.CompApp=Companion app, for a second screen
fr.CompApp=App compagnon, pour un second écran
en.Desktop=Create a desktop shortcut
fr.Desktop=Créer un raccourci sur le bureau
en.Guide=Kiffeurs guide
fr.Guide=Guide de Kiffeurs
en.OpenGuide=Open the guide
fr.OpenGuide=Ouvrir le guide
en.OpenTip=Support Kiffeurs: open the tip page (optional, any amount)
fr.OpenTip=Soutenir Kiffeurs : ouvrir la page de don (facultatif, montant libre)
en.NoVise=VISE 1.0.1 or newer was not found in this folder. Kiffeurs needs it.%n%nSelect the folder of your launcher, the one that holds tequila.exe. If VISE is missing, install it first: github.com/letilav0/VISE
fr.NoVise=VISE 1.0.1 ou plus récent est introuvable dans ce dossier. Kiffeurs en a besoin.%n%nChoisissez le dossier de votre lanceur, celui qui contient tequila.exe. Si VISE manque, installez-le d'abord : github.com/letilav0/VISE
en.NoViseShort=VISE not found here. Select the folder of your launcher.
fr.NoViseShort=VISE introuvable ici. Choisissez le dossier de votre lanceur.
en.Found=VISE found. The mod goes into:
fr.Found=VISE trouvé. Le mod va dans :
en.NotOurs=This folder is not Kiffeurs, so nothing was changed:%n%1
fr.NotOurs=Ce dossier n'est pas Kiffeurs, rien n'a été changé :%n%1
en.Running=The game is running. Close it, then try again.
fr.Running=Le jeu tourne. Fermez-le, puis recommencez.

[Types]
Name: "full"; Description: "{cm:TypeFull}"
Name: "mod"; Description: "{cm:TypeMod}"
Name: "custom"; Description: "{cm:TypeCustom}"; Flags: iscustom

[Components]
Name: "mod"; Description: "{cm:CompMod}"; Types: full mod custom; Flags: fixed
Name: "app"; Description: "{cm:CompApp}"; Types: full

[Tasks]
Name: "bureau"; Description: "{cm:Desktop}"; Components: app

[InstallDelete]
; une mise a jour repart d'un dossier propre
Type: filesandordirs; Name: "{app}\packages\kiffeurs"; Check: AvecVise('')
Type: filesandordirs; Name: "{app}\native\packages\kiffeurs"; Check: AvecVise('native')
Type: filesandordirs; Name: "{app}\mods\textures\kiffeurs_feet"; Check: AvecViseTex('')
Type: filesandordirs; Name: "{app}\native\mods\textures\kiffeurs_feet"; Check: AvecViseTex('native')
Type: filesandordirs; Name: "{app}\mods\textures\kiffeurs_ongles"; Check: AvecViseTex('')
Type: filesandordirs; Name: "{app}\native\mods\textures\kiffeurs_ongles"; Check: AvecViseTex('native')

[UninstallDelete]
Type: filesandordirs; Name: "{app}\mods\textures\kiffeurs_feet"
Type: filesandordirs; Name: "{app}\native\mods\textures\kiffeurs_feet"
Type: filesandordirs; Name: "{app}\mods\textures\kiffeurs_ongles"
Type: filesandordirs; Name: "{app}\native\mods\textures\kiffeurs_ongles"

[Files]
; le lanceur a deux moteurs : le mod va dans chacun de ceux qui ont VISE
Source: "..\mod\kiffeurs\*"; Excludes: "\tests,\textures"; DestDir: "{app}\packages\kiffeurs"; Components: mod; Check: AvecVise(''); Flags: ignoreversion recursesubdirs
Source: "..\mod\kiffeurs\*"; Excludes: "\tests,\textures"; DestDir: "{app}\native\packages\kiffeurs"; Components: mod; Check: AvecVise('native'); Flags: ignoreversion recursesubdirs
; textures HD par defaut (Studio Propre) si vise-textures.asi est present
Source: "..\mod\kiffeurs\textures\clean\*"; DestDir: "{app}\mods\textures\kiffeurs_feet"; Components: mod; Check: AvecViseTex(''); Flags: ignoreversion recursesubdirs skipifsourcedoesntexist
Source: "..\mod\kiffeurs\textures\clean\*"; DestDir: "{app}\native\mods\textures\kiffeurs_feet"; Components: mod; Check: AvecViseTex('native'); Flags: ignoreversion recursesubdirs skipifsourcedoesntexist
; palette salon 3D ongles longs si vise-textures.asi est present
Source: "..\mod\kiffeurs\textures\ongles\*"; DestDir: "{app}\mods\textures\kiffeurs_ongles"; Components: mod; Check: AvecViseTex(''); Flags: ignoreversion recursesubdirs skipifsourcedoesntexist
Source: "..\mod\kiffeurs\textures\ongles\*"; DestDir: "{app}\native\mods\textures\kiffeurs_ongles"; Components: mod; Check: AvecViseTex('native'); Flags: ignoreversion recursesubdirs skipifsourcedoesntexist
; bibliotheque complete des packs .dgtex pour l'app compagnon (changement de pack en un clic)
Source: "..\mod\kiffeurs\textures\*"; DestDir: "{#Chez}\textures"; Components: app; Flags: ignoreversion recursesubdirs skipifsourcedoesntexist
; l'anglais choisi ici est aussi celui du mod et de l'app, si le joueur n'a encore rien regle
Source: "mod_en.json"; DestDir: "{app}\scripts\.data"; DestName: "kiffeurs.json"; Languages: en; Components: mod; Check: AvecVise(''); Flags: onlyifdoesntexist uninsneveruninstall
Source: "mod_en.json"; DestDir: "{app}\native\scripts\.data"; DestName: "kiffeurs.json"; Languages: en; Components: mod; Check: AvecVise('native'); Flags: onlyifdoesntexist uninsneveruninstall
Source: "app_en.json"; DestDir: "{userappdata}\Kiffeurs"; DestName: "settings.json"; Languages: en; Components: app; Flags: onlyifdoesntexist uninsneveruninstall

Source: "..\companion\target\release\kiffeurs.exe"; DestDir: "{#Chez}"; DestName: "Kiffeurs.exe"; Components: app; Flags: ignoreversion
Source: "..\guide\*"; DestDir: "{#Chez}\guide"; Flags: ignoreversion recursesubdirs
Source: "..\companion\app\icons\icon.ico"; DestDir: "{#Chez}"; DestName: "Kiffeurs.ico"; Flags: ignoreversion
Source: "..\companion\LICENSE"; DestDir: "{#Chez}"; DestName: "LICENSE.txt"; Flags: ignoreversion
Source: "..\companion\THIRD-PARTY.txt"; DestDir: "{#Chez}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\Kiffeurs\Kiffeurs"; Filename: "{#Chez}\Kiffeurs.exe"; Components: app
Name: "{autoprograms}\Kiffeurs\{cm:Guide}"; Filename: "{#Chez}\guide\GUIDE.{language}.html"
Name: "{autodesktop}\Kiffeurs"; Filename: "{#Chez}\Kiffeurs.exe"; Tasks: bureau

[Run]
Filename: "{#Chez}\guide\GUIDE.{language}.html"; Description: "{cm:OpenGuide}"; Flags: postinstall shellexec nowait skipifsilent
Filename: "{#Tip}"; Description: "{cm:OpenTip}"; Flags: postinstall shellexec nowait skipifsilent

[Code]
var
  Ligne: TNewStaticText;
  Cherche: Boolean;
  Trouve: string;

function Lit(Fichier: string): string;
var
  Brut: AnsiString;
begin
  Result := '';
  if LoadStringFromFile(Fichier, Brut) then Result := UTF8Decode(Brut);
end;

{ un moteur qui a VISE, avec les paquets (1.0.1 ou plus recent) }
function MoteurVise(Dossier: string): Boolean;
var
  Fiche: string;
begin
  Fiche := Lit(AddBackslash(Dossier) + 'vise-bundle.json');
  Result := FileExists(AddBackslash(Dossier) + 'plugins\vise-luau.asi') and ((Fiche = '') or (Pos('"packages"', Fiche) > 0));
end;

function AvecVise(Sous: string): Boolean;
begin
  Result := MoteurVise(AddBackslash(WizardDirValue) + Sous);
end;

function AvecViseTex(Sous: string): Boolean;
var
  D: string;
begin
  D := AddBackslash(AddBackslash(WizardDirValue) + Sous);
  Result := MoteurVise(D) and FileExists(D + 'plugins\vise-textures.asi');
end;

function EstLanceur(Dossier: string): Boolean;
begin
  Result := (Dossier <> '') and (MoteurVise(Dossier) or MoteurVise(AddBackslash(Dossier) + 'native'));
end;

function HexVal(C: Char): Integer;
begin
  if (C >= '0') and (C <= '9') then Result := Ord(C) - Ord('0')
  else if (C >= 'a') and (C <= 'f') then Result := Ord(C) - Ord('a') + 10
  else if (C >= 'A') and (C <= 'F') then Result := Ord(C) - Ord('A') + 10
  else Result := -1;
end;

function EstCheminAbsolu(G: string): Boolean;
var
  C: Char;
  P: Integer;
begin
  Result := False;
  if Length(G) < 3 then Exit;
  C := G[1];
  if (((C >= 'A') and (C <= 'Z')) or ((C >= 'a') and (C <= 'z'))) and (G[2] = ':') and ((G[3] = '\') or (G[3] = '/')) then
  begin
    Result := True;
    Exit;
  end;
  if (G[1] = '\') and (G[2] = '\') then
  begin
    P := Pos('\', Copy(G, 3, Length(G) - 2));
    Result := (P > 1) and (2 + P < Length(G));
  end;
end;

procedure SauteBlancs(const S: string; var I: Integer);
begin
  while (I <= Length(S)) and ((S[I] = ' ') or (S[I] = #9) or (S[I] = #10) or (S[I] = #13)) do Inc(I);
end;

function LitChaineJson(const S: string; var I: Integer; var Val: string): Boolean;
var
  H0, H1, H2, H3: Integer;
begin
  Result := False;
  Val := '';
  if (I > Length(S)) or (S[I] <> '"') then Exit;
  Inc(I);
  while I <= Length(S) do
  begin
    if S[I] = '"' then
    begin
      Inc(I);
      Result := True;
      Exit;
    end;
    if (S[I] = '\') and (I < Length(S)) then
    begin
      if S[I + 1] = '\' then begin Val := Val + '\'; I := I + 2; end
      else if S[I + 1] = '"' then begin Val := Val + '"'; I := I + 2; end
      else if S[I + 1] = '/' then begin Val := Val + '/'; I := I + 2; end
      else if S[I + 1] = 'n' then begin Val := Val + #10; I := I + 2; end
      else if S[I + 1] = 'r' then begin Val := Val + #13; I := I + 2; end
      else if S[I + 1] = 't' then begin Val := Val + #9; I := I + 2; end
      else if (S[I + 1] = 'u') and (I + 5 <= Length(S)) then
      begin
        H0 := HexVal(S[I + 2]); H1 := HexVal(S[I + 3]);
        H2 := HexVal(S[I + 4]); H3 := HexVal(S[I + 5]);
        if (H0 >= 0) and (H1 >= 0) and (H2 >= 0) and (H3 >= 0) then
          Val := Val + Chr(H0 * 4096 + H1 * 256 + H2 * 16 + H3);
        I := I + 6;
      end
      else begin Val := Val + S[I + 1]; I := I + 2; end;
    end
    else
    begin
      Val := Val + S[I];
      Inc(I);
    end;
  end;
  Val := '';
end;

{ lit une valeur texte dans launcher-config.json (ex. paths.larpExe ou paths.gameDir) }
function SelonTequilaCle(Cle: string): string;
var
  S, Tok, Val, Secours: string;
  I, Prof: Integer;
  DansPaths: Boolean;
begin
  Result := '';
  Secours := '';
  S := Lit(ExpandConstant('{userappdata}\app.tequila.launcher\launcher-config.json'));
  I := 1;
  Prof := 0;
  DansPaths := False;
  while I <= Length(S) do
  begin
    SauteBlancs(S, I);
    if I > Length(S) then Break;
    if S[I] = '{' then
    begin
      Inc(Prof);
      Inc(I);
    end
    else if S[I] = '}' then
    begin
      if DansPaths and (Prof = 2) then DansPaths := False;
      if Prof > 0 then Dec(Prof);
      Inc(I);
    end
    else if S[I] = '"' then
    begin
      if not LitChaineJson(S, I, Tok) then Break;
      SauteBlancs(S, I);
      if (I <= Length(S)) and (S[I] = ':') then
      begin
        Inc(I);
        SauteBlancs(S, I);
        if (Prof = 1) and (Tok = 'paths') and (I <= Length(S)) and (S[I] = '{') then
        begin
          DansPaths := True;
          Inc(Prof);
          Inc(I);
        end
        else if (I <= Length(S)) and (S[I] = '"') then
        begin
          if not LitChaineJson(S, I, Val) then Break;
          if DansPaths and (Prof = 2) and (Tok = Cle) then
          begin
            Result := Val;
            Exit;
          end;
          if (Prof = 1) and (Tok = Cle) and (Secours = '') then Secours := Val;
        end;
      end;
    end
    else
      Inc(I);
  end;
  Result := Secours;
end;

{ le lanceur Tequila note lui-meme ou est son moteur }
function SelonTequila(): string;
var
  S: string;
begin
  S := SelonTequilaCle('larpExe');
  if S <> '' then Result := ExtractFileDir(S) else Result := '';
end;

function SelonWindows(Racine: Integer): string;
var
  Cles: TArrayOfString;
  I: Integer;
  Ou: string;
begin
  Result := '';
  if not RegGetSubkeyNames(Racine, 'Software\Microsoft\Windows\CurrentVersion\Uninstall', Cles) then Exit;
  for I := 0 to GetArrayLength(Cles) - 1 do
    if RegQueryStringValue(Racine, 'Software\Microsoft\Windows\CurrentVersion\Uninstall\' + Cles[I], 'InstallLocation', Ou) and EstLanceur(Ou) then
    begin
      Result := RemoveBackslashUnlessRoot(Ou);
      Exit;
    end;
end;

function Fouille(Base: string; Fond: Integer): string;
var
  R: TFindRec;
begin
  Result := '';
  if not FindFirst(Base + '*', R) then Exit;
  try
    repeat
      if ((R.Attributes and FILE_ATTRIBUTE_DIRECTORY) <> 0) and (R.Name <> '.') and (R.Name <> '..') and (Pos('$', R.Name) = 0) and (CompareText(R.Name, 'Windows') <> 0) then
      begin
        if EstLanceur(Base + R.Name) then Result := Base + R.Name
        else if Fond > 1 then Result := Fouille(Base + R.Name + '\', Fond - 1);
      end;
    until (Result <> '') or not FindNext(R);
  finally
    FindClose(R);
  end;
end;

function DossierTrouve(Param: string): string;
var
  I: Integer;
begin
  if not Cherche then
  begin
    Cherche := True;
    Trouve := SelonTequila();
    if not EstLanceur(Trouve) then Trouve := SelonWindows(HKCU);
    if Trouve = '' then Trouve := SelonWindows(HKLM);
    for I := Ord('C') to Ord('Z') do
      if Trouve = '' then Trouve := Fouille(Chr(I) + ':\', 2);
    if Trouve = '' then Trouve := 'C:\Tequila';
  end;
  Result := Trouve;
end;

{ on accepte aussi un sous-dossier du lanceur }
function Racine(Choisi: string): string;
var
  Nom: string;
begin
  Result := RemoveBackslashUnlessRoot(Trim(Choisi));
  Nom := Lowercase(ExtractFileName(Result));
  if (Nom = 'packages') or (Nom = 'plugins') or (Nom = 'mods') or (Nom = 'scripts') then Result := ExtractFileDir(Result);
  if (CompareText(ExtractFileName(Result), 'native') = 0) and FileExists(AddBackslash(ExtractFileDir(Result)) + 'tequila.exe') then Result := ExtractFileDir(Result);
end;

procedure MontreDossier(Sender: TObject);
var
  D: string;
begin
  D := AddBackslash(Racine(WizardForm.DirEdit.Text));
  if EstLanceur(D) then
  begin
    Ligne.Caption := CustomMessage('Found');
    if MoteurVise(D) then Ligne.Caption := Ligne.Caption + #13#10 + '  ' + D + 'packages\kiffeurs';
    if MoteurVise(D + 'native') then Ligne.Caption := Ligne.Caption + #13#10 + '  ' + D + 'native\packages\kiffeurs';
  end
  else Ligne.Caption := CustomMessage('NoViseShort');
end;

procedure InitializeWizard();
begin
  Ligne := TNewStaticText.Create(WizardForm);
  Ligne.Parent := WizardForm.SelectDirPage;
  Ligne.AutoSize := False;
  Ligne.WordWrap := True;
  Ligne.Left := WizardForm.DirEdit.Left;
  Ligne.Top := WizardForm.DirEdit.Top + WizardForm.DirEdit.Height + ScaleY(12);
  Ligne.Width := WizardForm.SelectDirPage.ClientWidth - Ligne.Left - ScaleX(4);
  Ligne.Height := ScaleY(64);
  WizardForm.DirEdit.OnChange := @MontreDossier;
  MontreDossier(nil);
end;

{ un programme de ce dossier tourne, autre que le lanceur : c'est le jeu }
function JeuOuvert(Dossier: string): Boolean;
var
  Wmi, Service, Liste: Variant;
  D: string;
begin
  D := AddBackslash(Dossier);
  StringChangeEx(D, '\', '\\', True);
  StringChangeEx(D, '[', '[[]', True);
  StringChangeEx(D, '''', '\''', True);
  try
    Wmi := CreateOleObject('WbemScripting.SWbemLocator');
    Service := Wmi.ConnectServer('.', 'root\cimv2');
    Liste := Service.ExecQuery('SELECT Name FROM Win32_Process WHERE (ExecutablePath LIKE ''' + D + '%'' AND NOT Name LIKE ''%launcher%'') OR (Name = ''tequila.exe'' AND ExecutablePath IS NULL)');
    Result := Liste.Count > 0;
  except
    Result := False;
  end;
end;

function PasKiffeurs(Dossier: string): Boolean;
begin
  Result := DirExists(Dossier) and (Pos('"kiffeurs"', Lit(AddBackslash(Dossier) + 'vise.mod.json')) = 0);
end;

{ ce qui empeche d'installer, ou rien }
function Souci(Dossier: string): string;
var
  I: Integer;
  P: string;
begin
  Result := '';
  if not EstLanceur(Dossier) then
  begin
    Result := CustomMessage('NoVise');
    Exit;
  end;
  for I := 0 to 1 do
  begin
    P := AddBackslash(Dossier);
    if I = 1 then P := P + 'native\';
    if MoteurVise(P) and PasKiffeurs(P + 'packages\kiffeurs') then Result := FmtMessage(CustomMessage('NotOurs'), [P + 'packages\kiffeurs']);
  end;
  if (Result = '') and JeuOuvert(Dossier) then Result := CustomMessage('Running');
end;

function NextButtonClick(Page: Integer): Boolean;
var
  S: string;
begin
  Result := True;
  if Page <> wpSelectDir then Exit;
  WizardForm.DirEdit.Text := Racine(WizardForm.DirEdit.Text);
  S := Souci(WizardDirValue);
  Result := S = '';
  if not Result then SuppressibleMsgBox(S, mbError, MB_OK, IDOK);
end;

{ encore une fois juste avant d'ecrire : le jeu a pu etre lance entre-temps }
function PrepareToInstall(var NeedsRestart: Boolean): string;
begin
  Result := Souci(WizardDirValue);
end;

{ garantit game-dir.txt a la racine du lanceur si vise-textures.asi est present et qu'il manque }
procedure CurStepChanged(CurStep: TSetupStep);
var
  Rac, G, Gd: string;
  NeedGd: Boolean;
begin
  if CurStep <> ssPostInstall then Exit;
  if not WizardIsComponentSelected('mod') then Exit;
  Rac := AddBackslash(WizardDirValue);
  if DirExists(Rac + 'data\ttdb') then Exit;
  Gd := Rac + 'game-dir.txt';
  if FileExists(Gd) then Exit;
  NeedGd := (AvecViseTex('') and not FileExists(Gd))
         or (AvecViseTex('native') and not FileExists(Rac + 'native\game-dir.txt'));
  if not NeedGd then Exit;
  G := Trim(SelonTequilaCle('gameDir'));
  if EstCheminAbsolu(G) and DirExists(AddBackslash(G) + 'data\ttdb') then
    SaveStringToFile(Gd, UTF8Encode(G), False);
end;

function InitializeUninstall(): Boolean;
begin
  Result := not JeuOuvert(ExpandConstant('{app}'));
  if not Result then SuppressibleMsgBox(CustomMessage('Running'), mbError, MB_OK, IDOK);
end;

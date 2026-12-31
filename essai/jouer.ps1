# Appuie sur JOUER dans mon lanceur portable, verifie le profil, attend la fin du jeu, recontrole la vraie sauvegarde.
Set-Location D:\Kiffeur\essai
function Get-Version($d){ "Tequila $((Get-Item $d\tequila-launcher.exe).VersionInfo.FileVersion), VISE $((Get-Content $d\native\vise-bundle.json -Raw | ConvertFrom-Json).version)" }
$ici=Get-Version D:\Kiffeur\runtime; $joueur=Get-Version E:\vodkaGTA\tequila; "sandbox : $ici ; joueur : $joueur"; if($ici -ne $joueur){ "ARRET : sandbox perimee"; exit 1 }
python -I calme.py; if($LASTEXITCODE){ exit 1 }
.\garde.ps1; if($LASTEXITCODE){ exit 1 }
if(Get-Process tequila -ErrorAction SilentlyContinue){ "un jeu tourne deja"; exit 1 }
python -I verrou.py prendre; if($LASTEXITCODE){ exit 1 }
$d=Get-Date
pwsh -NoProfile -File .\lanceur.ps1 -Bouton JOUER; if($LASTEXITCODE){ python -I verrou.py rendre; exit 1 }
$p=$null; for($i=0;$i -lt 240 -and -not $p;$i++){ Start-Sleep -Milliseconds 500; $p=Get-Process tequila -ErrorAction SilentlyContinue | Where-Object Path -like 'D:\Kiffeur\*' | Select-Object -First 1 }
if(-not $p){ "le jeu n'a pas demarre"; python -I verrou.py rendre; exit 1 }
"jeu : $($p.Path) pid $($p.Id)"
$l=$null; for($i=0;$i -lt 60 -and -not $l;$i++){ Start-Sleep -Milliseconds 500; $l=Get-ChildItem D:\Kiffeur\runtime\logs -File -ErrorAction SilentlyContinue | Where-Object LastWriteTime -gt $d | Select-String -Pattern "the player's: [^;]+" | Select-Object -Last 1 }
if($l){ $l.Matches[0].Value } else { "profil non lu dans les journaux" }
if($l -and $l.Line -notmatch [regex]::Escape("the player's: D:\Kiffeur\essai\data")){ Get-Process tequila | Where-Object Path -like 'D:\Kiffeur\*' | Stop-Process -Force; "ARRET : profil inattendu"; python -I verrou.py rendre; exit 2 }
while(Get-Process tequila -ErrorAction SilentlyContinue | Where-Object Path -like 'D:\Kiffeur\*'){ Start-Sleep 3 }
"jeu ferme"; python -I verrou.py rendre; .\garde.ps1; exit $LASTEXITCODE

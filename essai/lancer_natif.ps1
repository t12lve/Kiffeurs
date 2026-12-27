# Lance le moteur natif de Tequila sur la COPIE du profil, depuis la COPIE de Tequila.
# S'arrete seul si le journal montre un autre profil. La vraie sauvegarde n'est jamais ouverte par le jeu.
Set-Location D:\Kiffeur\essai
python -I calme.py; if($LASTEXITCODE){ exit 1 }
.\garde.ps1; if($LASTEXITCODE){ exit 1 }
python -I verrou.py prendre; if($LASTEXITCODE){ exit 1 }
$t="D:\Kiffeur\runtime"; $log="D:\Kiffeur\essai\natif.log"
$env:LARP_GAME_DIR="E:\vodkaGTA\gamu\game"; $env:LARP_CACHE_DIR="D:\Kiffeur\runtime_cache"; $env:LARP_DATA_DIR="D:\Kiffeur\essai\data"; $env:LARP_MODS_DIR="$t\mods"
$env:LARP_MNK_BINDINGS="E:\vodkaGTA\gamu\game\bindings.ini"; $env:LARP_RT="hardware"; $env:LARP_OWNED="9PN4LLBR8RCH,9PLVSSH8849X"; $env:LARP_CONSOLE="series-x"; $env:LARP_SKIP_INTRO="1"
$env:LARP_VSYNC="1"; $env:LARP_ASYNC_COMPUTE="1"; $env:LARP_WEATHER_FIX="1"; $env:LARP_QUAD_PREWARM="1"
$p=Start-Process "$t\native\tequila.exe" -ArgumentList '-skipToIIS' -WorkingDirectory "$t\native" -RedirectStandardOutput $log -RedirectStandardError "$log.err" -PassThru
for($i=0;$i -lt 40;$i++){ Start-Sleep -Milliseconds 500; $l=Select-String -Path $log,"$log.err" -Pattern "the player's: " -ErrorAction SilentlyContinue | Select-Object -First 1; if($l){ break } }
if(-not $l -or $l.Line -notmatch [regex]::Escape("the player's: D:\Kiffeur\essai\data")){ Stop-Process -Id $p.Id -Force; "ARRET : profil inattendu. $($l.Line)"; python -I verrou.py rendre; exit 2 }
"profil de la copie confirme ; pid $($p.Id)"
$p.WaitForExit(); "jeu ferme"; python -I verrou.py rendre; .\garde.ps1; exit $LASTEXITCODE

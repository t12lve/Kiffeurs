# Lance Tequila sur la COPIE du profil. La vraie sauvegarde n'est jamais ouverte par le jeu.
$d="D:\Kiffeur"; $t="D:\Kiffeur\runtime"
$env:LARP_GAME_DIR="E:\vodkaGTA\gamu\game"; $env:LARP_CACHE_DIR="$d\runtime_cache"; $env:LARP_DATA_DIR="D:\Kiffeur\essai\data"
$env:LARP_MNK_BINDINGS="E:\vodkaGTA\gamu\game\bindings.ini"; $env:LARP_RT="hardware"; $env:LARP_OWNED="9PN4LLBR8RCH,9PLVSSH8849X"
$env:LARP_QUAD_PREWARM="1"; $env:LARP_LAZY_PIPELINES="1"; $env:LARP_VSYNC="1"; $env:LARP_ASYNC_COMPUTE="1"; $env:LARP_WEATHER_FIX="1"
Set-Location $t
& "$t\tequila.exe" run "E:\vodkaGTA\gamu\game\game_scarlett_master.exe" --execute --console series-x -- -skipToIIS *> D:\Kiffeur\essai\tequila.log

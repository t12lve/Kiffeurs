# Installe ou retire le mod Kiffeurs dans le lanceur Tequila. Ne touche ni au jeu ni aux sauvegardes.
#   installer.ps1 [-Retirer] [-Lanceur <dossier de tequila.exe>]
param([switch]$Retirer, [string]$Lanceur)
$ErrorActionPreference = 'Stop'
# français si Windows est en français, sinon anglais
function Dire($fr, $en) { if ((Get-UICulture).TwoLetterISOLanguageName -eq 'fr') { $fr } else { $en } }
try {
    $config = Join-Path $env:APPDATA 'app.tequila.launcher\launcher-config.json'
    $cfgObj = $null
    if (Test-Path -LiteralPath $config) {
        try { $cfgObj = Get-Content -LiteralPath $config -Raw -Encoding UTF8 | ConvertFrom-Json } catch {}
    }
    if (-not $Lanceur) {
        if (-not $cfgObj -or -not $cfgObj.paths -or -not $cfgObj.paths.larpExe) { throw (Dire "Lanceur Tequila introuvable. Ouvrez-le une fois, puis recommencez." "Tequila launcher not found. Open it once, then try again.") }
        $Lanceur = Split-Path $cfgObj.paths.larpExe
    }
    if (-not (Test-Path -LiteralPath (Join-Path $Lanceur 'tequila.exe'))) { throw (Dire "Pas de tequila.exe dans « $Lanceur »." "No tequila.exe in `"$Lanceur`".") }
    if (Get-Process tequila -ErrorAction SilentlyContinue) { throw (Dire "Le jeu tourne. Fermez-le, puis recommencez." "The game is running. Close it, then try again.") }
    # le lanceur a deux moteurs : le mod va dans chacun de ceux qui ont VISE
    $moteurs = @(@($Lanceur, (Join-Path $Lanceur 'native')) | Where-Object { Test-Path -LiteralPath (Join-Path $_ 'plugins\vise-luau.asi') })
    if (-not $moteurs) { throw (Dire "VISE n'est pas installé dans « $Lanceur ». Kiffeurs en a besoin." "VISE is not installed in `"$Lanceur`". Kiffeurs needs it.") }
    $places = @($moteurs | ForEach-Object { Join-Path $_ 'packages\kiffeurs' })
    # d'abord tout vérifier : on ne remplace qu'un dossier de Kiffeurs
    foreach ($la in $places) {
        if (-not (Test-Path -LiteralPath $la)) { continue }
        $fiche = Join-Path $la 'vise.mod.json'
        if (-not (Test-Path -LiteralPath $fiche) -or (Get-Content -LiteralPath $fiche -Raw | ConvertFrom-Json).id -ne 'kiffeurs') { throw (Dire "« $la » n'est pas Kiffeurs. Rien n'a été changé." "`"$la`" is not Kiffeurs. Nothing was changed.") }
    }
    $moteursTex = @()
    foreach ($la in $places) {
        $moteur = Split-Path (Split-Path $la)
        $pieds = Join-Path $moteur 'mods\textures\kiffeurs_feet'
        $ongles = Join-Path $moteur 'mods\textures\kiffeurs_ongles'
        if (Test-Path -LiteralPath $la) { Remove-Item -LiteralPath $la -Recurse -Force }
        if ($Retirer) {
            if (Test-Path -LiteralPath $pieds) { Remove-Item -LiteralPath $pieds -Recurse -Force }
            if (Test-Path -LiteralPath $ongles) { Remove-Item -LiteralPath $ongles -Recurse -Force }
            Dire "Retiré : $la" "Removed: $la"; continue
        }
        New-Item -ItemType Directory -Force (Split-Path $la) | Out-Null
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'mod\kiffeurs') $la -Recurse
        $srcPieds = Join-Path $PSScriptRoot 'textures\clean'
        if (-not (Test-Path -LiteralPath $srcPieds)) { $srcPieds = Join-Path $PSScriptRoot 'mod\kiffeurs\textures\clean' }
        $srcOngles = Join-Path $PSScriptRoot 'textures\ongles'
        if (-not (Test-Path -LiteralPath $srcOngles)) { $srcOngles = Join-Path $PSScriptRoot 'mod\kiffeurs\textures\ongles' }
        if (Test-Path -LiteralPath (Join-Path $moteur 'plugins\vise-textures.asi')) {
            $moteursTex += $moteur
            if (Test-Path -LiteralPath $srcPieds) {
                if (Test-Path -LiteralPath $pieds) { Remove-Item -LiteralPath $pieds -Recurse -Force }
                New-Item -ItemType Directory -Force (Split-Path $pieds) | Out-Null
                Copy-Item -LiteralPath $srcPieds $pieds -Recurse
            }
            if (Test-Path -LiteralPath $srcOngles) {
                if (Test-Path -LiteralPath $ongles) { Remove-Item -LiteralPath $ongles -Recurse -Force }
                New-Item -ItemType Directory -Force (Split-Path $ongles) | Out-Null
                Copy-Item -LiteralPath $srcOngles $ongles -Recurse
            }
        }
        Dire "Installé : $la" "Installed: $la"
    }
    # Pour les utilisateurs Tequila hors VODKA lançant tequila.exe directement (sans LARP_GAME_DIR),
    # vise-textures.asi cherche game-dir.txt à la racine du lanceur. On ne l'écrit que s'il manque.
    if (-not $Retirer -and $moteursTex.Count -gt 0 -and -not (Test-Path -LiteralPath (Join-Path $Lanceur 'data\ttdb') -PathType Container)) {
        $gdFile = Join-Path $Lanceur 'game-dir.txt'
        $manqueGd = (-not (Test-Path -LiteralPath $gdFile)) -and (@($moteursTex | Where-Object { (-not (Test-Path -LiteralPath (Join-Path $_ 'game-dir.txt'))) -and (-not (Test-Path -LiteralPath (Join-Path $_ 'data\ttdb') -PathType Container)) }).Count -gt 0)
        if ($manqueGd -and $cfgObj -and $cfgObj.paths -and $cfgObj.paths.gameDir) {
            $cfgGameDir = ([string]$cfgObj.paths.gameDir).Trim()
            if ($cfgGameDir -match '^([A-Za-z]:[\\/]|\\\\[^\\]+[\\/][^\\]+)' -and (Test-Path -LiteralPath (Join-Path $cfgGameDir 'data\ttdb') -PathType Container)) {
                [System.IO.File]::WriteAllText($gdFile, $cfgGameDir, (New-Object System.Text.UTF8Encoding($false)))
            }
        }
    }
    if ($Retirer) { Dire "Au prochain lancement, Lucia aura son look d'origine." "Next time you play, Lucia will have her own look back." } else { Dire "C'est prêt. Lancez le jeu avec JOUER, puis la touche O en partie, ou ouvrez Kiffeurs.exe." "Ready. Start the game with the PLAY button, then press O in game, or open Kiffeurs.exe." }
} catch { "$($_.Exception.Message)"; exit 1 }

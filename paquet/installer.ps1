# Installe ou retire le mod Kiffeurs dans le lanceur Tequila. Ne touche ni au jeu ni aux sauvegardes.
#   installer.ps1 [-Retirer] [-Lanceur <dossier de tequila.exe>]
param([switch]$Retirer, [string]$Lanceur)
$ErrorActionPreference = 'Stop'
# français si Windows est en français, sinon anglais
function Dire($fr, $en) { if ((Get-UICulture).TwoLetterISOLanguageName -eq 'fr') { $fr } else { $en } }
try {
    if (-not $Lanceur) {
        $config = Join-Path $env:APPDATA 'app.tequila.launcher\launcher-config.json'
        if (-not (Test-Path -LiteralPath $config)) { throw (Dire "Lanceur Tequila introuvable. Ouvrez-le une fois, puis recommencez." "Tequila launcher not found. Open it once, then try again.") }
        $Lanceur = Split-Path (Get-Content -LiteralPath $config -Raw -Encoding UTF8 | ConvertFrom-Json).paths.larpExe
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
    foreach ($la in $places) {
        if (Test-Path -LiteralPath $la) { Remove-Item -LiteralPath $la -Recurse -Force }
        if ($Retirer) { Dire "Retiré : $la" "Removed: $la"; continue }
        New-Item -ItemType Directory -Force (Split-Path $la) | Out-Null
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'mod\kiffeurs') $la -Recurse
        Dire "Installé : $la" "Installed: $la"
    }
    if ($Retirer) { Dire "Au prochain lancement, Lucia aura son look d'origine." "Next time you play, Lucia will have her own look back." } else { Dire "C'est prêt. Lancez le jeu avec JOUER, puis F11 en partie, ou ouvrez Kiffeurs.exe." "Ready. Start the game with the PLAY button, then press F11 in game, or open Kiffeurs.exe." }
} catch { "$($_.Exception.Message)"; exit 1 }

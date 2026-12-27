# Installe ou retire le mod Kiffeurs dans le lanceur Tequila. Ne touche ni au jeu ni aux sauvegardes.
#   installer.ps1 [-Retirer] [-Lanceur <dossier de tequila.exe>]
param([switch]$Retirer, [string]$Lanceur)
$ErrorActionPreference = 'Stop'
try {
    if (-not $Lanceur) {
        $config = Join-Path $env:APPDATA 'app.tequila.launcher\launcher-config.json'
        if (-not (Test-Path -LiteralPath $config)) { throw "Lanceur Tequila introuvable. Ouvrez-le une fois, puis recommencez." }
        $Lanceur = Split-Path (Get-Content -LiteralPath $config -Raw -Encoding UTF8 | ConvertFrom-Json).paths.larpExe
    }
    if (-not (Test-Path -LiteralPath (Join-Path $Lanceur 'tequila.exe'))) { throw "Pas de tequila.exe dans « $Lanceur »." }
    if (Get-Process tequila -ErrorAction SilentlyContinue) { throw "Le jeu tourne. Fermez-le, puis recommencez." }
    # le lanceur a deux moteurs : le mod va dans chacun de ceux qui ont VISE
    $moteurs = @(@($Lanceur, (Join-Path $Lanceur 'native')) | Where-Object { Test-Path -LiteralPath (Join-Path $_ 'plugins\vise-luau.asi') })
    if (-not $moteurs) { throw "VISE n'est pas installé dans « $Lanceur ». Kiffeurs en a besoin." }
    $places = @($moteurs | ForEach-Object { Join-Path $_ 'packages\kiffeurs' })
    # d'abord tout vérifier : on ne remplace qu'un dossier de Kiffeurs
    foreach ($la in $places) {
        if (-not (Test-Path -LiteralPath $la)) { continue }
        $fiche = Join-Path $la 'vise.mod.json'
        if (-not (Test-Path -LiteralPath $fiche) -or (Get-Content -LiteralPath $fiche -Raw | ConvertFrom-Json).id -ne 'kiffeurs') { throw "« $la » n'est pas Kiffeurs. Rien n'a été changé." }
    }
    foreach ($la in $places) {
        if (Test-Path -LiteralPath $la) { Remove-Item -LiteralPath $la -Recurse -Force }
        if ($Retirer) { "Retiré : $la"; continue }
        New-Item -ItemType Directory -Force (Split-Path $la) | Out-Null
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'mod\kiffeurs') $la -Recurse
        "Installé : $la"
    }
    if ($Retirer) { "Au prochain lancement, Lucia aura son look d'origine." } else { "C'est prêt. Lancez le jeu avec JOUER, puis F11 en partie, ou ouvrez Kiffeurs.exe." }
} catch { "$($_.Exception.Message)"; exit 1 }

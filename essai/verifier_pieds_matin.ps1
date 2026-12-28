<#
.SYNOPSIS
  Kit de vérification rapide (< 5 min) pour les détails des pieds de Lucia (Kiffeurs).
.EXAMPLE
  .\essai\verifier_pieds_matin.ps1 -Status
  .\essai\verifier_pieds_matin.ps1 -Preset deep
  .\essai\verifier_pieds_matin.ps1 -Companion
  .\essai\verifier_pieds_matin.ps1 -CheckLog
#>
param(
    [ValidateSet('stock', 'clean', 'deep', 'sand', 'dirty')]
    [string]$Preset,
    [switch]$Status,
    [switch]$CheckLog,
    [switch]$SyncMod,
    [switch]$Companion
)
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$TexRoot = Join-Path $Root 'mod\kiffeurs\textures'
$RuntimeRoot = Join-Path $Root 'runtime'
$Engines = @(
    (Join-Path $RuntimeRoot 'native'),
    $RuntimeRoot
) | Where-Object { Test-Path -LiteralPath (Join-Path $_ 'plugins\vise-luau.asi') }

function Write-Ok($msg)   { Write-Host "[OK]   $msg" -ForegroundColor Green }
function Write-Warn($msg) { Write-Host "[WARN] $msg" -ForegroundColor Yellow }
function Write-Err($msg)  { Write-Host "[ERR]  $msg" -ForegroundColor Red }

function Test-WindowsAbsolutePath([string]$p) {
    return ($null -ne $p) -and ($p -match '^([A-Za-z]:[\\/]|\\\\[^\\]+[\\/][^\\]+)')
}

function Read-GameDirTxt([string]$file) {
    if (-not (Test-Path -LiteralPath $file)) { return $null }
    # Miroir exact de vise::launcher::read_game_dir_txt (runner_paths.hpp) : premiere ligne uniquement
    $first = Get-Content -LiteralPath $file -Encoding UTF8 -TotalCount 1 -ErrorAction SilentlyContinue
    if ($null -eq $first) { return $null }
    $line = ([string]$first).Trim()
    if ($line.Length -ge 2 -and $line.StartsWith('"') -and $line.EndsWith('"')) {
        $line = $line.Substring(1, $line.Length - 2)
    }
    if (-not $line) { return $null }
    return $line
}

function Get-TequilaGameDir {
    $cfg = Join-Path $env:APPDATA 'app.tequila.launcher\launcher-config.json'
    if (-not (Test-Path -LiteralPath $cfg)) { return $null }
    try {
        $obj = Get-Content -LiteralPath $cfg -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($obj -and $obj.paths -and $obj.paths.gameDir) {
            $gd = ([string]$obj.paths.gameDir).Trim()
            if ((Test-WindowsAbsolutePath $gd) -and (Test-Path -LiteralPath (Join-Path $gd 'data\ttdb') -PathType Container)) {
                return $gd
            }
        }
    } catch {}
    return $null
}

function Ensure-GameDirTxt {
    if (Test-Path -LiteralPath (Join-Path $RuntimeRoot 'data\ttdb') -PathType Container) { return }
    $texEngines = @($Engines | Where-Object { Test-Path -LiteralPath (Join-Path $_ 'plugins\vise-textures.asi') })
    if ($texEngines.Count -eq 0) { return }
    $gdFile = Join-Path $RuntimeRoot 'game-dir.txt'
    if (Test-Path -LiteralPath $gdFile) { return }
    $missing = @($texEngines | Where-Object { (-not (Test-Path -LiteralPath (Join-Path $_ 'game-dir.txt'))) -and (-not (Test-Path -LiteralPath (Join-Path $_ 'data\ttdb') -PathType Container)) })
    if ($missing.Count -eq 0) { return }
    $gd = Get-TequilaGameDir
    if ($gd) {
        [System.IO.File]::WriteAllText($gdFile, $gd, (New-Object System.Text.UTF8Encoding($false)))
        Write-Ok "game-dir.txt cree -> $gdFile ($gd)"
    } else {
        Write-Warn "game-dir.txt absent et paths.gameDir introuvable dans app.tequila.launcher\launcher-config.json"
    }
}

if ($SyncMod) {
    foreach ($eng in $Engines) {
        $dst = Join-Path $eng 'packages\kiffeurs'
        $src = Join-Path $Root 'mod\kiffeurs'
        New-Item -ItemType Directory -Force (Join-Path $dst 'scripts\lib') | Out-Null
        Copy-Item -LiteralPath (Join-Path $src 'vise.mod.json') (Join-Path $dst 'vise.mod.json') -Force
        Copy-Item -LiteralPath (Join-Path $src 'scripts\main.luau') (Join-Path $dst 'scripts\main.luau') -Force
        Copy-Item -Path (Join-Path $src 'scripts\lib\*.luau') (Join-Path $dst 'scripts\lib') -Force
        $stalePkgTex = Join-Path $dst 'textures'
        if (Test-Path -LiteralPath $stalePkgTex) { Remove-Item -LiteralPath $stalePkgTex -Recurse -Force }
        Write-Ok "Mod synchronise -> $dst"
    }
    Ensure-GameDirTxt
}

if ($Companion) {
    $exe = Join-Path $Root 'companion\target\release\kiffeurs.exe'
    if (-not (Test-Path -LiteralPath $exe)) { throw "App compagnon introuvable : $exe" }
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $exe
    $psi.WorkingDirectory = Split-Path -Parent $exe
    $psi.UseShellExecute = $false
    $psi.EnvironmentVariables['KIFFEURS_GAME_DIR'] = $RuntimeRoot
    $psi.EnvironmentVariables['KIFFEURS_TEXTURES_DIR'] = $TexRoot
    [System.Diagnostics.Process]::Start($psi) | Out-Null
    Write-Ok "App compagnon lancee sur le bac a sable ($RuntimeRoot) — ne touche pas E:\vodkaGTA\tequila"
}

function Sync-StoragePack($eng, $presetName) {
    if (Get-Process tequila -ErrorAction SilentlyContinue) { return }
    $store = Join-Path $eng 'scripts\.data\kiffeurs.json'
    try {
        if (Test-Path -LiteralPath $store) {
            $obj = Get-Content -LiteralPath $store -Raw -Encoding UTF8 | ConvertFrom-Json
        } else {
            New-Item -ItemType Directory -Force (Split-Path $store) | Out-Null
            $obj = [PSCustomObject]@{}
        }
        if (-not ($obj.PSObject.Properties.Name -contains 'skin') -or $null -eq $obj.skin) {
            $obj | Add-Member -NotePropertyName 'skin' -NotePropertyValue ([PSCustomObject]@{}) -Force
        }
        $obj.skin | Add-Member -NotePropertyName 'pack' -NotePropertyValue $presetName -Force
        $tmpStore = "$store.tmp"
        $json = ($obj | ConvertTo-Json -Depth 10)
        $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
        [System.IO.File]::WriteAllText($tmpStore, $json, $utf8NoBom)
        Move-Item -LiteralPath $tmpStore -Destination $store -Force
    } catch {
        Write-Warn "Impossible de synchroniser skin.pack dans $store : $($_.Exception.Message)"
    }
}

if ($Preset) {
    if (Get-Process tequila -ErrorAction SilentlyContinue) {
        Write-Warn "tequila.exe tourne : le pack sera applique au prochain lancement du jeu."
    }
    foreach ($eng in $Engines) {
        $dst = Join-Path $eng 'mods\textures\kiffeurs_feet'
        if ($Preset -eq 'stock') {
            if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Recurse -Force }
            Sync-StoragePack $eng 'stock'
            Write-Ok "Retour au jeu d'origine (stock) -> $dst supprime"
        } else {
            $src = Join-Path $TexRoot $Preset
            if (-not (Test-Path -LiteralPath (Join-Path $src 'preset.json'))) {
                throw "Pack introuvable : $src (relancez python outils\pieds_textures.py)"
            }
            if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Recurse -Force }
            New-Item -ItemType Directory -Force (Split-Path $dst) | Out-Null
            Copy-Item -LiteralPath $src $dst -Recurse
            Sync-StoragePack $eng $Preset
            $n = (Get-ChildItem -LiteralPath $dst -Filter '*.dgtex').Count
            Write-Ok "Pack '$Preset' installe ($n fichiers .dgtex) -> $dst"
        }
    }
    if ($Preset -ne 'stock') { Ensure-GameDirTxt }
}

if ($CheckLog) {
    $candidates = @(
        (Join-Path $RuntimeRoot 'native\vise.log'),
        (Join-Path $RuntimeRoot 'vise.log')
    ) | Where-Object { Test-Path -LiteralPath $_ } | Sort-Object { (Get-Item -LiteralPath $_).LastWriteTime } -Descending
    $log = if ($candidates) { $candidates[0] } else { Join-Path $RuntimeRoot 'native\vise.log' }
    if (-not (Test-Path -LiteralPath $log)) {
        Write-Err "Journal introuvable : $log"
        exit 1
    }
    $lines = Get-Content -LiteralPath $log -Encoding UTF8 -ErrorAction SilentlyContinue
    Write-Host "`n=== Verification vise.log ($log) ===" -ForegroundColor Cyan
    $vt = $lines | Select-String '\[vise-textures\]'
    if (-not $vt) {
        Write-Err "Aucune ligne [vise-textures] trouvee dans vise.log !"
    } else {
        Write-Ok "$($vt.Count) lignes [vise-textures] trouvees"
        $vt | Select-Object -First 30 | ForEach-Object { Write-Host "  $($_.Line)" }
        $vtBad = $vt | Select-String -Pattern 'NOT changing|skipped|doing nothing|hook not active|failed|standby|game folder not found|nothing hooked|faulted|budget full' -CaseSensitive:$false
        if ($vtBad) {
            Write-Err "Alertes [vise-textures] detectees :"
            $vtBad | ForEach-Object { Write-Host "  $($_.Line)" -ForegroundColor Red }
        } else {
            Write-Ok "Zero alerte [vise-textures] (aucun skip/refus de pool)"
        }
    }
    $keys = @(
        @{ Name = 'Albedo Lucia (512x1024 BC7 sRGB)'; Key = '684784BDAAF9DD3C' },
        @{ Name = 'Normale pieds (512x1024 BC7)';     Key = '5091E86DE6196BC3' },
        @{ Name = 'Materiau/AO/Rough (1024x1024 BC7)';Key = '9BAF566E90F2368A' },
        @{ Name = 'Detail normale (512x1024 BC5)';    Key = 'B7A892D94937FDF0' }
    )
    Write-Host "`n--- Cles textures Lucia ---" -ForegroundColor Cyan
    foreach ($k in $keys) {
        $hit = $vt | Select-String $k.Key
        if ($hit) { Write-Ok "$($k.Name) [$($k.Key)] -> CHARGE ($($hit.Count) ligne(s))" }
        else      { Write-Warn "$($k.Name) [$($k.Key)] -> non vu (lancez le jeu ou verifiez mods\textures\kiffeurs_feet)" }
    }
    Write-Host "`n--- Kiffeurs Luau ---" -ForegroundColor Cyan
    $kif = $lines | Select-String -Pattern 'kiffeurs' -CaseSensitive:$false
    $errs = $kif | Select-String -Pattern 'error|failed|echec|nil' -CaseSensitive:$false
    if ($kif) { Write-Ok "Kiffeurs charge ($($kif.Count) lignes)" } else { Write-Warn "Aucune ligne Kiffeurs trouvee" }
    if ($errs) {
        Write-Err "Erreurs Kiffeurs detectees :"
        $errs | ForEach-Object { Write-Host "  $($_.Line)" -ForegroundColor Red }
    } else {
        Write-Ok "Zero erreur Luau Kiffeurs"
    }
}

if ($Status -or (-not $Preset -and -not $CheckLog -and -not $SyncMod -and -not $Companion)) {
    Write-Host "`n=== Etat pret pour le test du matin ===" -ForegroundColor Cyan
    foreach ($p in @('clean', 'deep', 'sand', 'dirty')) {
        $d = Join-Path $TexRoot $p
        $n = if (Test-Path -LiteralPath $d) { (Get-ChildItem -LiteralPath $d -Filter '*.dgtex').Count } else { 0 }
        if ($n -eq 4) { Write-Ok "Pack source '$p' : 4/4 .dgtex prets" } else { Write-Err "Pack source '$p' incomplet ($n/4)" }
    }
    foreach ($eng in $Engines) {
        $hasTex = Test-Path -LiteralPath (Join-Path $eng 'plugins\vise-textures.asi')
        $hasSkin = Test-Path -LiteralPath (Join-Path $eng 'packages\kiffeurs\scripts\lib\skin.luau')
        $dupPkgTex = Test-Path -LiteralPath (Join-Path $eng 'packages\kiffeurs\textures')
        $activeFile = Join-Path $eng 'mods\textures\kiffeurs_feet\preset.json'
        $active = if (Test-Path -LiteralPath $activeFile) { (Get-Content -LiteralPath $activeFile -Raw | ConvertFrom-Json).preset } else { 'stock' }
        Write-Host "Moteur : $eng"
        if ($hasTex)  { Write-Ok  "  vise-textures.asi present" } else { Write-Err "  vise-textures.asi absent" }
        if ($hasTex) {
            $gdEng = Join-Path $eng 'game-dir.txt'
            $gdRoot = Join-Path $RuntimeRoot 'game-dir.txt'
            $gdSrc = if (Test-Path -LiteralPath $gdEng) { $gdEng } elseif (Test-Path -LiteralPath $gdRoot) { $gdRoot } else { $null }
            if ($gdSrc) {
                $gdVal = Read-GameDirTxt $gdSrc
                if ((Test-WindowsAbsolutePath $gdVal) -and (Test-Path -LiteralPath (Join-Path $gdVal 'data\ttdb') -PathType Container)) {
                    Write-Ok "  game-dir.txt valide ($gdSrc -> $gdVal)"
                } else {
                    Write-Err "  game-dir.txt invalide ($gdSrc -> '$gdVal', chemin absolu ou data\ttdb introuvable)"
                }
            } else {
                Write-Warn "  game-dir.txt absent (vise-textures depend de LARP_GAME_DIR — lancez -SyncMod)"
            }
        }
        if ($hasSkin) { Write-Ok  "  mod kiffeurs (avec onglet Pieds / skin.luau) installe" } else { Write-Warn "  mod kiffeurs pas encore synchronise (lancez -SyncMod)" }
        if ($dupPkgTex) { Write-Err "  packages\kiffeurs\textures present (risque de doublon vise-textures — relancez -SyncMod)" }
        Write-Ok "  Pack HD actif au lancement : $active"
    }
    $exe = Join-Path $Root 'companion\target\release\kiffeurs.exe'
    if (Test-Path -LiteralPath $exe) {
        $fi = Get-Item -LiteralPath $exe
        Write-Ok "App compagnon compilee : $($fi.FullName) ($($fi.LastWriteTime))"
    } else {
        Write-Warn "App compagnon non compilee : $exe"
    }
}

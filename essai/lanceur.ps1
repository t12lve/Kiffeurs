# Ouvre MON lanceur portable (copie) et appuie sur son bouton de jeu. Profil : essai\data. Jamais le lanceur du joueur.
param([string]$Bouton='', [switch]$Liste)
Set-Location D:\Kiffeur\essai
Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes
$exe='D:\Kiffeur\runtime\tequila-launcher.exe'
$cfg=Get-Content D:\Kiffeur\runtime\launcher-config.json -Raw | ConvertFrom-Json
if($cfg.paths.dataDir -ne 'D:\Kiffeur\essai\data'){ "ARRET : profil inattendu $($cfg.paths.dataDir)"; exit 2 }
$p=Get-Process tequila-launcher -ErrorAction SilentlyContinue | Where-Object Path -eq $exe | Select-Object -First 1
if(-not $p){ $p=Start-Process $exe -WorkingDirectory D:\Kiffeur\runtime -PassThru; Start-Sleep 8; $p.Refresh() }
"lanceur pid $($p.Id)"
$A=[Windows.Automation.AutomationElement]
$c=New-Object Windows.Automation.PropertyCondition($A::ProcessIdProperty,$p.Id)
$w=$A::RootElement.FindFirst('Children',$c)
$b=New-Object Windows.Automation.PropertyCondition($A::ControlTypeProperty,[Windows.Automation.ControlType]::Button)
$all=$w.FindAll('Descendants',$b); if($all.Count -lt 3){ Start-Sleep 4; $all=$w.FindAll('Descendants',$b) }
if($Liste -or -not $Bouton){ $all | ForEach-Object { "[$($_.Current.Name)] actif=$($_.Current.IsEnabled)" }; $t=New-Object Windows.Automation.PropertyCondition($A::ControlTypeProperty,[Windows.Automation.ControlType]::Text); ($w.FindAll('Descendants',$t) | ForEach-Object { $_.Current.Name }) -join ' | '; exit 0 }
$e=$all | Where-Object { $_.Current.Name -eq $Bouton } | Select-Object -First 1
if(-not $e){ "bouton introuvable : $Bouton"; exit 3 }
$e.GetCurrentPattern([Windows.Automation.InvokePattern]::Pattern).Invoke(); "appuye : $Bouton"

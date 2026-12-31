# Compare la vraie sauvegarde a l'empreinte prise avant le mod. Code 1 si un fichier a change.
$s="$env:APPDATA\app.tequila.launcher\data\7952987A\saves"
$n=Get-ChildItem $s -Recurse -File | Sort-Object FullName | ForEach-Object { "$((Get-FileHash $_.FullName -Algorithm SHA256).Hash)  $($_.FullName.Substring($s.Length+1))" }
$d=@(Compare-Object (Get-Content D:\Kiffeur\sauvegarde_protegee\2026-12-31_avant_essai_ongles\empreinte.txt) $n)
"vraie sauvegarde : $($n.Count) fichiers, $($d.Count) differences"; if($d.Count){ $d | Format-Table -AutoSize | Out-String -Width 200; exit 1 }

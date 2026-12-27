# Image de la fenetre du jeu que j'ai lance. Usage : ecran.ps1 NOM
param($nom='ecran')
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System; using System.Runtime.InteropServices;
public class W { [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out R r); [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow(); [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint f); [DllImport("user32.dll")] public static extern bool SetProcessDPIAware(); public struct R { public int l,t,r,b; } }
'@
[void][W]::SetProcessDPIAware()
$p=Get-Process tequila | Where-Object { $_.Path -like "D:\Kiffeur\*" } | Sort-Object { $_.MainWindowHandle -eq 0 } | Select-Object -First 1; $h=$p.MainWindowHandle; $r=New-Object W+R; [void][W]::GetWindowRect($h,[ref]$r)
"pid $($p.Id) $($r.r-$r.l)x$($r.b-$r.t) devant=$([W]::GetForegroundWindow() -eq $h)"
$b=New-Object Drawing.Bitmap ($r.r-$r.l),($r.b-$r.t); $g=[Drawing.Graphics]::FromImage($b); $dc=$g.GetHdc(); [void][W]::PrintWindow($h,$dc,2); $g.ReleaseHdc($dc)
$w=1600; $o=New-Object Drawing.Bitmap $b,$w,([int]($b.Height*$w/$b.Width)); $o.Save("D:\Kiffeur\essai\captures\$nom.jpg",[Drawing.Imaging.ImageFormat]::Jpeg)

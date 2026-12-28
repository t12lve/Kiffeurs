"""Assemble dans dist : Kiffeurs.zip, Kiffeurs-Setup-v*.exe (Inno Setup 6), Kiffeurs-v*-Installer.zip (pour les hébergeurs) et SHA256SUMS.txt. A lancer apres `cargo build --release` dans companion."""
import hashlib, json, os, shutil, subprocess, zipfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent; D = R / "dist/Kiffeurs"
if D.exists(): shutil.rmtree(D)
shutil.copytree(R / "paquet", D)
shutil.copytree(R / "mod/kiffeurs", D / "mod/kiffeurs", ignore=shutil.ignore_patterns("tests", "textures"))
if (R / "mod/kiffeurs/textures").is_dir():
    shutil.copytree(R / "mod/kiffeurs/textures", D / "textures")
shutil.copy(R / "companion/target/release/kiffeurs.exe", D / "Kiffeurs.exe")
shutil.copy(R / "companion/LICENSE", D / "LICENSE.txt")
shutil.copy(R / "companion/ui/fonts/OFL-Archivo.txt", D / "OFL-Archivo.txt")
shutil.copy(R / "companion/THIRD-PARTY.txt", D / "THIRD-PARTY.txt")
shutil.copytree(R / "guide", D / "guide")
shutil.make_archive(str(D), "zip", D.parent, "Kiffeurs")
print(D, sum(f.stat().st_size for f in D.rglob("*") if f.is_file()) // 1024, "Ko")
V = json.loads((R / "mod/kiffeurs/vise.mod.json").read_text(encoding="utf-8"))["version"]
iscc = shutil.which("ISCC") or os.path.join(os.environ["LOCALAPPDATA"], r"Programs\Inno Setup 6\ISCC.exe")
subprocess.run([iscc, "/Qp", f"/DVersion={V}", str(R / "installeur/Kiffeurs.iss")], check=True)
setup_name = f"Kiffeurs-Setup-v{V}.exe"
inst_zip_name = f"Kiffeurs-v{V}-Installer.zip"
with zipfile.ZipFile(D.parent / inst_zip_name, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
    zf.write(D.parent / setup_name, setup_name)
    for extra in ("LISEZMOI.txt", "README.txt", "LICENSE.txt"):
        zf.write(D / extra, extra)
sommes = [f'{hashlib.sha256((D.parent / n).read_bytes()).hexdigest()}  {n}' for n in (setup_name, inst_zip_name, "Kiffeurs.zip")]
(D.parent / "SHA256SUMS.txt").write_text("\n".join(sommes) + "\n", newline="\n"); print("\n".join(sommes))

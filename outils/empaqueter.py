"""Assemble dist/Kiffeurs et son zip : app, mod, installeur. A lancer apres `cargo build --release` dans companion."""
import shutil
from pathlib import Path
R = Path(__file__).resolve().parent.parent; D = R / "dist/Kiffeurs"
if D.exists(): shutil.rmtree(D)
shutil.copytree(R / "paquet", D)
shutil.copytree(R / "mod/kiffeurs", D / "mod/kiffeurs", ignore=shutil.ignore_patterns("tests"))
shutil.copy(R / "companion/target/release/kiffeurs.exe", D / "Kiffeurs.exe")
shutil.copy(R / "companion/LICENSE", D / "LICENSE.txt")
shutil.copy(R / "companion/ui/fonts/OFL-Archivo.txt", D / "OFL-Archivo.txt")
shutil.make_archive(str(D), "zip", D.parent, "Kiffeurs")
print(D, sum(f.stat().st_size for f in D.rglob("*") if f.is_file()) // 1024, "Ko")

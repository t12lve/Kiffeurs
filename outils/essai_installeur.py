"""Essaie dist/Kiffeurs/installer.ps1 sur un faux lanceur a deux moteurs."""
import filecmp, shutil, subprocess, tempfile
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "dist/Kiffeurs"; F = Path(tempfile.mkdtemp())
def lance(ou, *plus):
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(D / "installer.ps1"), "-Lanceur", str(ou), *plus], capture_output=True)
    return r.returncode
def meme(a, b):
    c = filecmp.dircmp(a, b); return not (c.left_only or c.right_only or c.diff_files) and all(meme(a / s, b / s) for s in c.common_dirs)
P = [F / "packages/kiffeurs", F / "native/packages/kiffeurs"]
try:
    assert lance(F) == 1, "sans tequila.exe"
    (F / "tequila.exe").touch(); assert lance(F) == 1, "sans VISE"
    for m in ("plugins", "native/plugins"): (F / m).mkdir(parents=True); (F / m / "vise-luau.asi").touch()
    P[1].mkdir(parents=True); (P[1] / "vise.mod.json").write_text('{"id":"autre"}')
    assert lance(F) == 1 and not P[0].exists() and (P[1] / "vise.mod.json").exists(), "le dossier d'un autre mod reste, et rien n'est pose"
    shutil.rmtree(P[1])
    for _ in range(2): assert lance(F) == 0 and all(meme(D / "mod/kiffeurs", p) for p in P), "installer, puis mettre a jour"
    assert lance(F, "-Retirer") == 0 and not any(p.exists() for p in P) and (F / "plugins/vise-luau.asi").exists(), "retirer"
    print("installeur : ok")
finally: shutil.rmtree(F)

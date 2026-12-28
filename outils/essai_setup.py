"""Essaie dist/Kiffeurs-Setup-v*.exe sur un faux lanceur a deux moteurs, puis le retire. S'arrete si Kiffeurs est deja installe sur ce PC."""
import filecmp, json, os, shutil, subprocess, sys, tempfile, time, winreg
from pathlib import Path
R = Path(__file__).resolve().parent.parent; S = sorted((R / "dist").glob("Kiffeurs-Setup-v*.exe"))[-1]
CHEZ = Path(os.environ["LOCALAPPDATA"]) / "Programs/Kiffeurs"; REGL = Path(os.environ["APPDATA"]) / "Kiffeurs/settings.json"
CLE = r"Software\Microsoft\Windows\CurrentVersion\Uninstall\{5B1E6C0D-9A37-4C58-8E21-C1FF3E0A5D29}_is1"
def connu():
    try: winreg.CloseKey(winreg.OpenKey(winreg.HKEY_CURRENT_USER, CLE)); return True
    except OSError: return False
if connu() or CHEZ.exists(): sys.exit("Kiffeurs est deja installe ici : essai arrete, rien n'a ete change")
regle_avant = REGL.exists(); T = Path(tempfile.mkdtemp()); F = T / "Lanceur d'essai [1]"
def lance(exe, *plus): return subprocess.run([str(exe), "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART", *plus], timeout=90).returncode
def pose(langue="en", ou=F): return lance(S, "/CURRENTUSER", f"/LANG={langue}", f"/DIR={ou}", f"/LOG={T / 'log.txt'}")
def retire():
    c = lance(CHEZ / "unins000.exe"); fin = time.time() + 20
    while (connu() or CHEZ.exists()) and c == 0 and time.time() < fin: time.sleep(.2)
    time.sleep(.5); return c
def meme(a, b):
    c = filecmp.dircmp(a, b); return set(c.left_only) <= {"tests", "textures"} and not (c.right_only or c.diff_files) and all(meme(a / s, b / s) for s in c.common_dirs)
M = R / "mod/kiffeurs"; P = [F / "packages/kiffeurs", F / "native/packages/kiffeurs"]; D = [F / "scripts/.data/kiffeurs.json", F / "native/scripts/.data/kiffeurs.json"]
def dit(quoi): print("ok ", quoi, flush=True)
jeu = None
try:
    F.mkdir(); (F / "tequila.exe").touch()
    assert pose() and not CHEZ.exists(); dit("sans VISE : refuse")
    for m in ("plugins", "native/plugins"): (F / m).mkdir(parents=True); (F / m / "vise-luau.asi").touch(); (F / m).parent.joinpath("vise-bundle.json").write_text('{"version":"0.9.10","features":[]}')
    assert pose() and not CHEZ.exists(); dit("VISE trop ancien : refuse")
    for m in (F, F / "native"): (m / "vise-bundle.json").write_text('{"version":"1.0.1","features": ["packages"]}')
    P[1].mkdir(parents=True); (P[1] / "vise.mod.json").write_text('{"id":"autre"}')
    assert pose() and not P[0].exists() and (P[1] / "vise.mod.json").exists() and not CHEZ.exists(); dit("dossier d'un autre mod : refuse, rien n'est change")
    shutil.rmtree(P[1]); (F / "packages/voisin").mkdir(parents=True); (F / "packages/voisin/a.txt").touch()
    jeu_exe = F / "native/tequila.exe"; shutil.copy(r"C:\Windows\System32\PING.EXE", jeu_exe)
    jeu = subprocess.Popen([str(jeu_exe), "-n", "300", "127.0.0.1"], stdout=subprocess.DEVNULL); time.sleep(.5)
    assert pose() and not P[0].exists() and not CHEZ.exists(); dit("jeu ouvert : refuse")
    jeu.kill(); jeu.wait()
    assert pose() == 0 and all(meme(M, p) for p in P); dit("installe dans les deux moteurs")
    assert filecmp.cmp(CHEZ / "Kiffeurs.exe", R / "companion/target/release/kiffeurs.exe", False) and meme(R / "guide", CHEZ / "guide") and (CHEZ / "LICENSE.txt").exists() and (CHEZ / "THIRD-PARTY.txt").exists(); dit("app, guide et licences")
    assert all(json.loads(d.read_text()) == {"settings": {"lang": "en"}} for d in D); assert regle_avant or json.loads(REGL.read_text()) == {"lang": "en"}; dit("anglais choisi : mod et app en anglais")
    (P[0] / "vieux.luau").touch(); D[1].write_text('{"settings":{"lang":"fr"},"looks":[1]}')
    assert pose() == 0 and all(meme(M, p) for p in P) and json.loads(D[1].read_text())["looks"] == [1]; dit("mise a jour : vieux fichiers partis, reglages gardes")
    jeu = subprocess.Popen([str(jeu_exe), "-n", "300", "127.0.0.1"], stdout=subprocess.DEVNULL); time.sleep(.5)
    assert retire() and P[0].exists(); dit("retrait avec le jeu ouvert : refuse"); jeu.kill(); jeu.wait()
    assert retire() == 0 and not any(p.exists() for p in P) and not CHEZ.exists() and not connu(); dit("retire")
    assert (F / "packages/voisin/a.txt").exists() and (F / "plugins/vise-luau.asi").exists() and D[1].exists(); dit("le reste du lanceur n'a pas bouge")
    shutil.rmtree(F / "native"); [d.unlink() for d in D if d.exists()]
    assert pose("fr") == 0 and meme(M, P[0]) and not (F / "native").exists() and not D[0].exists() and retire() == 0; dit("un seul moteur, en francais")
    print("setup : ok")
finally:
    if jeu: jeu.kill(); jeu.wait()
    if connu(): retire()
    if not regle_avant and REGL.exists(): REGL.unlink()
    shutil.rmtree(T, ignore_errors=True)

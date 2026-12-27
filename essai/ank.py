"""Chaque bijou de cheville par ordre au mod, trois vues. ank.py sortie id id ..."""
import subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from ordre import ordre
from serie import photo
from PIL import Image
ids = sys.argv[2:]; P = Image.new("RGB", (1950, 420 * len(ids)))
for r, i in enumerate(ids):
    s = ordre("ank=" + i); time.sleep(1.5); print(i, s["worn"]["ank"], s["why"])
    for k, c in enumerate((".5,.02,.2,16", ".0,.5,.12,16", "-.5,.05,.15,16")):
        subprocess.run([sys.executable, "camera.py", c + ",SKEL_L_Foot"]); time.sleep(1.3); P.paste(photo("o", (.25, 0, .75, .58)).resize((650, 420)), (k * 650, r * 420))
P.save(r"D:\Kiffeur\essai\captures\%s.jpg" % sys.argv[1], quality=88)

"""Photo des pieds par la camera libre de ShutterSix. Usage : photo.py NOM [azimut] [distance_m] [focale_mm] [hauteur_m]"""
import sys, shutil, json
sys.path.insert(0, r"D:\ShutterSix\tools\shuttersix-mcp")
from shuttersix_pipe import ShutterSixPipeClient
c = ShutterSixPipeClient(); a = sys.argv[1:] + [None] * 5
f = lambda v, d: float(v) if v else d
r = c.call("frame_subject", {"azimuth_deg": f(a[1], 20), "elevation_deg": 35, "distance_m": f(a[2], 0.9), "focal_mm": f(a[3], 50), "height_offset_m": f(a[4], -0.95)})
p = c.call("request_preview", {"settle_ms": 900}); d = p.get("data", p)
if not d.get("ok"): sys.exit("pas d'image : " + json.dumps(p)[:300])
shutil.copy(d["preview_path"], r"D:\Kiffeur\essai\captures\%s.jpg" % a[0]); print("captures/%s.jpg" % a[0])

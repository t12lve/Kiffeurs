"""Photo sous la camera d'essai. cliche.py nom [x0 y0 x1 y1]"""
import sys; sys.path.insert(0, r"D:\Kiffeur\essai")
from serie import photo
photo(sys.argv[1], [float(v) for v in sys.argv[2:6]] or None)

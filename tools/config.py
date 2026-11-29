"""Percorsi delle librerie di effetti. Cambiali con le variabili d'ambiente SIFT_EFFETTI e SIFT_EFFETTI_LYNX
oppure copia le due cartelle dentro ../effetti/ (nomi: EFFETTI e EFFETTI LYNX)."""
import os
_here=os.path.dirname(os.path.abspath(__file__))
_def=os.path.join(_here,"..","effetti")
def _pick(env,sub,fallback):
    p=os.environ.get(env)
    if p: return p.rstrip("/")+"/"
    loc=os.path.join(_def,sub)
    if os.path.isdir(loc): return loc+"/"
    return os.path.expanduser(fallback)
EFFETTI=_pick("SIFT_EFFETTI","EFFETTI","~/Desktop/COLLAB/EFFETTI/")
EFFETTI_LYNX=_pick("SIFT_EFFETTI_LYNX","EFFETTI LYNX","~/Desktop/COLLAB/EFFETTI LYNX/")

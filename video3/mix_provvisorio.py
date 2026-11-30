# Mix PROVVISORIO del video 3 (30/11): i 5 suoni di Davis (effetti/PROVVISORI, non nel repo)
# + suoni generati con earshot su richiesta di Davis (effetti/EARSHOT, nel repo).
# Quando arrivano EFFETTI e EFFETTI LYNX si puo' tornare a mix.py (mappa ufficiale).
import sys,os
H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(H,"..","tools"))
from mix_tools import mix
P=os.path.join(H,"..","effetti","PROVVISORI")+"/"; S=os.path.join(H,"..","effetti","EARSHOT")+"/"
wh=P+"argus_whoosh.wav"; hit=P+"box_stringe.wav"; pin=P+"pin_lynx.wav"; keys=P+"tasti.wav"; shim=P+"shimmer.wav"
noti=S+"notifica2.wav"; tap=S+"tap.wav"; pop=S+"pop.wav"; sw=S+"swoosh.wav"; tick=S+"tick.wav"; paper=S+"paper.wav"
pen=S+"marker2.wav"; chime=S+"chime.wav"; rise=S+"rise.wav"
N={'duck':False}
ev=[]
# 1 telefono 9:00
ev+=[(0.05,rise,-24,{'fade_in':.3,'duck':False}),(0.9,tick,-20,N),(1.3,tick,-20,N)]
# 2 arriva la prima email, tocco
ev+=[(3.0,noti,-14,{'trim':(0,1.0),'fade_out':.3,'duck':False}),(3.0,pin,-18,N),(5.3,tap,-14,N),(5.3,pop,-20,N)]
# 3 si apre la posta, righe che arrivano, scorrimento
ev+=[(5.7,wh,-14,N)]+[(6.05+i*.12,tick,-22,N) for i in range(6)]+[(7.6,sw,-19,{'fade_out':.3,'duck':False})]+[(7.8+i*.3,tick,-23,N) for i in range(7)]
# 4 pila: 23 email che cadono, conteggio
ev+=[(9.9,sw,-16,N)]+[(10.2+k*.04,tick,-21,N) for k in range(23)]+[(10.2+k*.04,paper,-24,N) for k in range(0,23,4)]+[(11.15,hit,-11,N)]
# 5 parlano di se: parole in corallo
ev+=[(12.3,wh,-15,N)]+[(13.2+i*.35,pen,-15,{'trim':(0,.5),'fade_out':.15,'duck':False}) for i in range(4)]+[(13.2+i*.35,hit,-22,N) for i in range(4)]
# 6 di nuovo il telefono 11:42
ev+=[(14.65,sw,-12,N),(15.45,pop,-17,N),(15.6,tick,-20,N),(16.0,tick,-20,N)]
# 7 email diversa, tocco
ev+=[(17.7,noti,-12,{'trim':(0,1.2),'fade_out':.4,'duck':False}),(17.75,shim,-22,{'trim':(0,.9),'fade_out':.4,'duck':False}),(20.0,tap,-14,N),(20.0,pop,-20,N)]
# 8 messaggio aperto: etichetta fonte, "vostro nuovo capannone" in menta
ev+=[(20.4,wh,-14,N),(21.0,pop,-16,N),(22.1,chime,-17,{'trim':(0,1.2),'fade_out':.4,'duck':False}),(22.1,pen,-18,{'trim':(0,.5),'fade_out':.15,'duck':False})]
# 9 cerchio verde: questo parla di te
ev+=[(24.0,rise,-17,{'fade_in':.1,'duck':False}),(25.2,wh,-12,N),(25.55,hit,-9,N)]
# 10 due pile
ev+=[(27.6,sw,-14,N),(28.0,sw,-15,N),(28.0,hit,-12,N),(28.4,tick,-18,N)]
# 11 domanda scritta a macchina
ev+=[(29.4,sw,-13,N),(30.2,pop,-18,N),(30.35,keys,-13,{'trim':(0,1.5),'fade_out':.25,'duck':False})]
# 12 card finale
ev+=[(32.4,rise,-16,N),(33.0,hit,-9,N),(33.0,shim,-10,{'reverb':.15,'duck':False}),(33.4,chime,-16,{'trim':(0,1.6),'fade_out':.6,'duck':False}),(34.1,tick,-18,N)]
mix(ev,total=36.4,out='build/sfx.wav',voice=[])

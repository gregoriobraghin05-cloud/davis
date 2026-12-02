# Prova direzione C: colpi secchi ai tagli, un tonfo per parola, tratto sulle barre, battito sotto la tensione.
import sys,os
H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(H,"..","tools"))
from mix_tools import mix
S=os.path.join(H,"..","effetti","EARSHOT")+"/"; P=os.path.join(H,"..","effetti","PROVVISORI")+"/"
colpo=S+"colpo.wav"; tonfo=S+"tonfo.wav"; tratto=S+"tratto.wav"; batt=S+"battito.wav"; tick=S+"tick.wav"; chime=S+"chime.wav"
hit=P+"box_stringe.wav"; shim=P+"shimmer.wav"
N={'duck':False}
ev=[(0.0,colpo,-6,N),(0.0,hit,-10,N)]                                   # il 23
ev+=[(a,tonfo,-12,N) for a in (0.55,0.85,1.05)]+[(1.25,tratto,-12,N)]
ev+=[(2.8,colpo,-8,N),(2.8,batt,-16,{'trim':(0,3.4),'fade_out':.4,'duck':False})]  # posta: battito sotto
ev+=[(a,tonfo,-13,N) for a in (3.0,3.95,4.85)]+[(a,tratto,-10,N) for a in (3.75,4.65,5.55)]
ev+=[(6.2,colpo,-7,N)]+[(a,tonfo,-12,N) for a in (6.25,6.5,6.75)]+[(6.85,hit,-9,N)]   # parlano di se
ev+=[(8.4,colpo,-8,N)]+[(a,tonfo,-14,N) for a in (8.7,8.95,9.2)]+[(9.6,tratto,-13,N),(10.1,tick,-16,N),(9.6,chime,-20,{'trim':(0,1.0),'fade_out':.4,'duck':False})]
ev+=[(12.4,colpo,-7,N)]+[(a,tonfo,-11,N) for a in (12.45,12.7)]+[(12.95,hit,-8,N)]
ev+=[(14.4,colpo,-6,N),(14.45,shim,-10,{'reverb':.15,'duck':False})]+[(a,tonfo,-14,N) for a in (14.85,15.0,15.4,15.55)]+[(15.6,chime,-15,{'trim':(0,1.6),'fade_out':.6,'duck':False}),(16.2,tick,-16,N)]
mix(ev,total=18.0,out='build/sfx.wav',voice=[])

import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","tools"))
from mix_tools import mix
from config import EFFETTI,EFFETTI_LYNX
import glob
E=EFFETTI; Y=EFFETTI_LYNX
g=lambda d,p:glob.glob(d+p)[0]
rise=g(E,"13.*");tiny=g(E,"11.*");mark=g(E,"17.*");glass=g(E,"18.*");punch=g(E,"12.*")
win=g(Y,"Soft_computer*");day=g(Y,"Giorno*");pap=g(Y,"Papers*");typ=g(Y,"Very_soft*");chat=g(Y,"Soft_chat*")
N={'duck':False}
# tempi da scene.html (bozza 4): T2=2.7 T3=5.1 T4=7.2 T5=9.3 T6=11.7 T7=13.8 T8=16.5 T9=18.9 T10=23.1 T11=25.2 T12=27.6 T13=30.6
ev=[(0.05,day,-12,N)]
for a in (2.7,5.1,7.2,9.3): ev.append((a,chat,-8,N))                     # notifica che arriva sulla pila
ev+=[(11.7,pap,-10,{'trim':(0,1.0),'fade_out':.3,'duck':False})]       # zoom indietro sul muro
for k in range(0,24,4): ev.append((11.85+k*.025,tiny,-17,N))            # cascata del muro
ev+=[(12.3,punch,-10,N),                                                 # "23 da lunedi"
(14.0,tiny,-14,N)]+[(14.6+i*.3,mark,-12,N) for i in range(4)]+[           # parlano di se
(16.8,chat,-7,N),(17.4,rise,-14,{'trim':(0,1.0),'fade_out':.3,'duck':False}),  # uno diverso
(18.9,win,-9,N),(19.9,mark,-10,N),                                       # messaggio aperto, fonte
(23.1,E+"15.wav" if os.path.exists(E+"15.wav") else g(E,"15.*"),-12,{'fade_out':.3,'duck':False}),(23.45,punch,-8,N),  # cerchio verde, parla di loro
(25.2,tiny,-13,N),(25.6,punch,-8,N),                                     # schermo diviso
(27.95,typ,-9,{'trim':(0,1.5),'fade_out':.25,'duck':False}),           # domanda
(30.6,punch,-8,N),(30.6,E+"19.wav",-6,{'duck':False,'reverb':.15}),(31.5,mark,-8,N),(31.6,tiny,-12,N),(31.7,glass,-8,N)]
mix(ev,total=34.0,out='build/sfx.wav',voice=[])

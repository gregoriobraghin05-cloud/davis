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
# tempi da scene.html (bozza 6): T2=3.0 TAP=5.3 T3=5.7 T4=9.9 T5=12.3 T6=15.3 T6B=17.7 TAP2=20.0 T7=20.4 T8=25.2 T9=27.6 T10=30.0 T11=33.0
w15=g(E,"15.*")
ev=[(0.05,day,-12,N),
(3.0,chat,-7,N),(5.3,tiny,-12,N),(5.7,win,-9,N)]                          # notifica, tocco, si apre la settimana
ev+=[(6.05+i*.12,tiny,-18,N) for i in range(0,6,2)]                       # righe che arrivano
ev+=[(9.9,pap,-10,{'trim':(0,1.0),'fade_out':.3,'duck':False})]          # zoom indietro sul muro
ev+=[(10.1+k*.1,tiny,-18,N) for k in range(6)]+[(10.8,punch,-10,N)]       # cascata, "23 in una settimana"
ev+=[(12.5,rise,-14,{'trim':(0,1.0),'fade_out':.3,'duck':False})]+[(13.2+i*.35,mark,-12,N) for i in range(4)]  # parlano di se
ev+=[(15.3,day,-12,N),(17.7,chat,-7,N),(20.0,tiny,-12,N),(20.4,win,-9,N),(21.0,tiny,-13,N),(22.1,mark,-10,N)]   # 11:42, notifica diversa, aperta, fonte
ev+=[(25.2,w15,-12,{'fade_out':.3,'duck':False}),(25.55,punch,-8,N)]      # cerchio verde
ev+=[(27.6,tiny,-13,N),(28.0,punch,-8,N)]                                 # due pile
ev+=[(30.35,typ,-9,{'trim':(0,1.5),'fade_out':.25,'duck':False})]        # domanda
ev+=[(33.0,punch,-8,N),(33.0,E+"19.wav",-6,{'duck':False,'reverb':.15}),(33.9,mark,-8,N),(34.0,tiny,-12,N),(34.1,glass,-8,N)]
mix(ev,total=36.4,out='build/sfx.wav',voice=[])

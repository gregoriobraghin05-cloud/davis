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
# tempi da scene.html: T2=3.0 T3=5.7 T4=7.8 T5=9.9 T6=12.3 T7=14.4 T8=17.1 T9=21.3 T10=23.4 T11=26.1
ev=[(0.05,day,-12,N)]
for a in (3.0,5.7,7.8,9.9): ev.append((a,chat,-8,N))          # notifica che arriva
for b in (5.7,7.8,9.9,12.3): ev.append((b,tiny,-15,N))        # notifica scartata
ev+=[(12.3,pap,-10,{'trim':(0,1.2),'fade_out':.3,'duck':False}),(13.2,rise,-14,{'trim':(0,1.0),'fade_out':.3,'duck':False}),
(14.4,chat,-7,N),(15.0,mark,-12,N),
(17.1,win,-9,N),(18.0,mark,-10,N),
(21.45,tiny,-13,N),(21.85,punch,-8,N),
(23.8,typ,-9,{'trim':(0,1.5),'fade_out':.25,'duck':False}),
(26.1,punch,-8,N),(26.1,E+"19.wav",-6,{'duck':False,'reverb':.15}),(27.0,mark,-8,N),(27.1,tiny,-12,N),(27.2,glass,-8,N)]
mix(ev,total=29.5,out='build/sfx.wav',voice=[])

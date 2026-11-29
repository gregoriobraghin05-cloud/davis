import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","tools"))
from mix_tools import mix
from config import EFFETTI,EFFETTI_LYNX
import glob
E=EFFETTI; Y=EFFETTI_LYNX
g=lambda d,p:glob.glob(d+p)[0]
tiny=g(E,"11.*");mark=g(E,"17.*");glass=g(E,"18.*");punch=g(E,"12.*")
flip=g(Y,"Single_card*");win=g(Y,"Soft_computer*");day=g(Y,"Giorno*");pap=g(Y,"Papers*");mir=g(Y,"Mirino_che_si*");mech=g(Y,"Mechanical*");typ=g(Y,"Very_soft*");rot=g(Y,"Rotary*");chat=g(Y,"Soft_chat*")
N={'duck':False}
ev=[(0.1,tiny,-9,N),(0.44,tiny,-9,N),(0.78,tiny,-9,N),(3.7,chat,-8,N),(4.3,tiny,-16,N)]
for i in range(4):
    t0=4.9+1.15*i
    ev+= [(t0,flip,-8,N),(t0+.4,E+"3.wav",-10,N),(t0+.75,punch,-4,N)]
ev+=[(10.0,E+"2.wav",-8,N),(10.2,win,-12,N),(11.8,mark,-12,N),(13.6,mark,-12,N),
(16.4,E+"10.wav",-2,N),(16.5,rot,-14,{'fade_out':.3,'trim':(0,4.2),'duck':False}),(20.3,E+"5.wav",-6,{'trim':(1.13,3.4),'fade_out':.1,'duck':False}),
(21.4,win,-10,N),(21.7,mech,-12,{'trim':(0,1.9),'fade_out':.3,'duck':False}),(21.89,tiny,-14,N),(22.34,tiny,-14,N),(22.79,tiny,-14,N),(23.24,tiny,-14,N),(23.4,mark,-14,N),
(23.6,mir,-8,N),(24.1,mech,-10,{'trim':(0,1.4),'fade_out':.25,'duck':False}),(24.7,E+"4.wav",-4,N),(25.5,win,-8,N),
(26.9,flip,-8,N),(27.0,tiny,-12,N),(28.9,flip,-8,N),(29.0,tiny,-12,N),(32.4,flip,-8,N),(32.6,flip,-8,N),(33.35,day,-8,N),
(33.5,typ,-14,{'trim':(0,2.4),'fade_out':.3,'duck':False}),(36.2,typ,-14,{'trim':(0,1.4),'fade_out':.2,'duck':False}),
(39.4,pap,-10,{'fade_out':.3,'duck':False}),(41.0,tiny,-10,N),(41.22,tiny,-10,N),(41.66,tiny,-10,N),(42.9,mir,-10,N),
(44.6,mech,-10,{'fade_out':.2,'duck':False}),(44.8,typ,-6,{'trim':(0,2.5),'fade_out':.3,'duck':False}),
(49.4,punch,-8,N),(50.1,punch,-6,N),(50.1,E+"19.wav",-6,{'duck':False,'reverb':.15}),(50.5,mark,-8,N),(51.2,tiny,-12,N),(51.3,glass,-8,N)]
mix(ev,total=54.5,out='build/sfx.wav',voice=[])

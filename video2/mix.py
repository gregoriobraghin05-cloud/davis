import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","tools"))
from mix_tools import mix
from config import EFFETTI,EFFETTI_LYNX
import glob
E=EFFETTI; Y=EFFETTI_LYNX
g=lambda d,p:glob.glob(d+p)[0]
wipe=g(E,"15.*");rise=g(E,"13.*");tiny=g(E,"11.*");mark=g(E,"17.*");glass=g(E,"18.*");punch=g(E,"12.*")
flip=g(Y,"Single_card*");win=g(Y,"Soft_computer*");day=g(Y,"Giorno*");pap=g(Y,"Papers*");mech=g(Y,"Mechanical*");typ=g(Y,"Very_soft*");chat=g(Y,"Soft_chat*")
N={'duck':False}
S=lambda t:round(t-0.6+(2.0 if t>=32.2 else 0)+4.0,2)
A=[(0.0,day,-12,N),(0.15,chat,-8,N),(3.4,mark,-12,N),(4.0,mark,-12,N),(4.6,mark,-12,N),(5.4,tiny,-16,N),(6.2,day,-12,N),(6.4,typ,-10,{'trim':(0,.6),'fade_out':.15,'duck':False}),(7.0,chat,-7,N)]
R=[(10.0,wipe,-10,{'fade_out':.3,'duck':False}),(10.4,tiny,-14,N),(13.1,tiny,-14,N),
(16.2,tiny,-14,N),(16.45,tiny,-14,N),(16.7,tiny,-14,N),(17.1,rise,-14,{'trim':(0,1.0),'fade_out':.3,'duck':False}),(18.1,punch,-8,N),(18.2,tiny,-14,N),(19.8,mark,-12,N),(20.7,mark,-12,N),
(23.85,tiny,-14,N),(24.6,tiny,-14,N),(24.72,tiny,-14,N),(24.84,tiny,-14,N),
(26.6,mark,-10,N),(26.7,tiny,-14,N),(28.2,mark,-10,N),(28.3,tiny,-14,N),(29.8,mark,-10,N),(29.9,tiny,-14,N),
(32.5,chat,-8,N),(33.7,typ,-10,{'trim':(0,.6),'fade_out':.15,'duck':False}),(34.3,chat,-8,N),(36.6,chat,-8,N),(37.4,typ,-10,{'trim':(0,.5),'fade_out':.15,'duck':False}),(37.9,chat,-8,N),
(40.0,mech,-10,{'trim':(0,.8),'fade_out':.2,'duck':False}),(40.2,typ,-8,{'trim':(0,1.0),'fade_out':.2,'duck':False}),(41.5,typ,-8,{'trim':(0,1.8),'fade_out':.25,'duck':False}),
(45.05,tiny,-14,N),(45.4,punch,-8,N),(46.1,punch,-6,N),(46.1,E+"19.wav",-6,{'duck':False,'reverb':.15}),(47.0,mark,-8,N),(47.1,tiny,-12,N),(47.2,glass,-8,N)]
ev=[(a+4.0,*r) for (a,*r) in A]+[(0.15,tiny,-12,N)]+[(S(t),*r) for (t,*r) in R]+[(35.8,day,-10,N)]
mix(ev,total=55.0,out='build/sfx.wav',voice=[])

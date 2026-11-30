# Mix PROVVISORIO del video 3: usa solo i 5 suoni di Davis caricati il 30/11 (effetti/PROVVISORI).
# Quando arrivano EFFETTI e EFFETTI LYNX si usa mix.py (mappa effetti ufficiale).
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","tools"))
from mix_tools import mix
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","effetti","PROVVISORI")+"/"
wh=P+"argus_whoosh.wav"; hit=P+"box_stringe.wav"; pin=P+"pin_lynx.wav"; keys=P+"tasti.wav"; shim=P+"shimmer.wav"
N={'duck':False}
ev=[
(3.0,pin,-12,N),                                   # arriva la prima email
(5.3,hit,-16,N),(5.7,wh,-14,N),                    # tocco, si apre la posta
(9.9,wh,-15,N),(10.2,keys,-17,{'trim':(0,1.0),'fade_out':.2,'duck':False}),(11.25,hit,-12,N),  # pila: conteggio fino a 23
(12.3,wh,-15,N)]+[(13.2+i*.35,hit,-19,N) for i in range(4)]+[   # parlano di se, parole in corallo
(15.3,wh,-16,N),                                   # di nuovo il telefono
(17.7,pin,-11,N),(17.75,shim,-22,{'trim':(0,.9),'fade_out':.4,'duck':False}),   # email diversa
(20.0,hit,-16,N),(20.4,wh,-14,N),                  # tocco, si apre
(22.1,shim,-20,{'trim':(0,1.0),'fade_out':.5,'duck':False}),   # si accende "vostro nuovo capannone"
(25.2,wh,-12,N),(25.55,hit,-10,N),                 # cerchio verde, questo parla di te
(27.6,wh,-14,N),(28.0,hit,-11,N),                  # due pile
(30.35,keys,-13,{'trim':(0,1.5),'fade_out':.25,'duck':False}),  # domanda scritta a macchina
(33.0,hit,-10,N),(33.0,shim,-9,{'reverb':.15,'duck':False}),     # card finale
]
mix(ev,total=36.4,out='build/sfx.wav',voice=[])

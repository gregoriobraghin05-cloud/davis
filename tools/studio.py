#!/usr/bin/env python3
"""SIFT video studio.
  python tools/studio.py shot  video2 0.2 5 13.5        -> frames/f_*.png + frames/sheet.png (striscia di controllo)
  python tools/studio.py render video2                  -> build/scenes/s*.mp4 (un file per scena)
  python tools/studio.py mix   video2                   -> build/sfx.wav
  python tools/studio.py build video2 v15               -> out/video2_v15.mp4 (render + mix + loudnorm)
Ogni video e' una cartella con scene.html (window.setT(t)), video.json (boundaries, total), mix.py (eventi sonori)."""
import sys, os, json, subprocess
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def cfg(v): return json.load(open(os.path.join(ROOT,v,"video.json")))
def page(pw,v):
    ex=os.environ.get("SIFT_CHROMIUM"); b=pw.chromium.launch(executable_path=ex) if ex else pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    pg.goto("file://"+os.path.join(ROOT,v,cfg(v)["scene"])); pg.wait_for_timeout(600); return b,pg
def shot(v,ts):
    from playwright.sync_api import sync_playwright
    d=os.path.join(ROOT,v,"frames"); os.makedirs(d,exist_ok=True); files=[]
    with sync_playwright() as p:
        b,pg=page(p,v)
        for t in ts:
            pg.evaluate(f"setT({t})"); f=os.path.join(d,f"f_{t}.png"); pg.screenshot(path=f); files.append(f)
        b.close()
    from PIL import Image
    ims=[Image.open(f).resize((360,450)) for f in files]
    W=Image.new("RGB",(360*min(6,len(ims)),450*((len(ims)+5)//6)),"white")
    for i,im in enumerate(ims): W.paste(im,((i%6)*360,(i//6)*450))
    W.save(os.path.join(d,"sheet.png")); print("striscia:",os.path.join(d,"sheet.png"))
def render(v):
    from playwright.sync_api import sync_playwright
    B=cfg(v)["boundaries"]; d=os.path.join(ROOT,v,"build","scenes"); os.makedirs(d,exist_ok=True)
    open(os.path.join(ROOT,v,"build","list.txt"),"w").write("".join(f"file 'scenes/s{k}.mp4'\n" for k in range(len(B)-1)))
    with sync_playwright() as p:
        b,pg=page(p,v)
        for k in range(len(B)-1):
            a,e=B[k],B[k+1]; n=round((e-a)*30); tmp=os.path.join(d,f"s{k}.tmp.mp4")
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-vcodec","mjpeg","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-r","30",tmp],stdin=subprocess.PIPE)
            for i in range(n):
                pg.evaluate(f"setT({a+i/30})"); ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
            ff.stdin.close()
            if ff.wait()!=0: sys.exit("ffmpeg fallito")
            os.rename(tmp,os.path.join(d,f"s{k}.mp4")); print("scena",k,"ok",n,"frame",flush=True)
        b.close()
def mix(v):
    os.makedirs(os.path.join(ROOT,v,"build"),exist_ok=True)
    subprocess.check_call([sys.executable,"mix.py"],cwd=os.path.join(ROOT,v))
def build(v,ver):
    render(v); mix(v); b=os.path.join(ROOT,v,"build"); out=os.path.join(ROOT,v,"out"); os.makedirs(out,exist_ok=True)
    sil=os.path.join(b,"silent.mp4"); o=os.path.join(out,f"{cfg(v)['name']}_{ver}.mp4")
    subprocess.check_call(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",os.path.join(b,"list.txt"),"-c","copy",sil])
    subprocess.check_call(["ffmpeg","-y","-loglevel","error","-i",sil,"-i",os.path.join(b,"sfx.wav"),"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-af","loudnorm=I=-17:TP=-2:LRA=9,alimiter=limit=0.79:level=false,aresample=48000","-shortest",o])
    print("pronto:",o)
if __name__=="__main__":
    c,v=sys.argv[1],sys.argv[2]
    if c=="shot": shot(v,[float(x) for x in sys.argv[3:]])
    elif c=="render": render(v)
    elif c=="mix": mix(v)
    elif c=="build": build(v,sys.argv[3])
    else: sys.exit(__doc__)

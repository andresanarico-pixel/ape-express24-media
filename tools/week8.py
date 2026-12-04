"""Settimana 8: reel 18 (Varese prov., prepara il sopralluogo), reel 19 (Monza, affitto) + stories.
Uso: python3 tools/week7.py stills 15 1,5,9,11 | video 15 out.mp4 | stories
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from reels import *
import reels
from week4 import cards
from week5 import checks

def mk(h1, sub1, h2, c2, foot2, h3, c3, cta_t):
    def s1(im, d, t, o):
        brand(d, o)
        head(d, h1[0], t, 0.0, o, colors=h1[1], size=h1[2], y=360)
        T(d, LEFT, 960 + rise(t, 1.0, 40), sub1, font("Inter-SemiBold", 52), SOFT, ap(t, 1.0) * o)
    def s2(im, d, u, o):
        brand(d, o)
        head(d, h2, u, 0.0, o, size=120, y=340)
        cards(d, u, o, c2)
        T(d, LEFT, 1420 + rise(u, 2.3, 30), foot2, font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)
    def s3(im, d, u, o):
        brand(d, o)
        head(d, h3[0], u, 0.0, o, size=h3[1], y=340)
        checks(d, u, o, c3)
    return [(0, 3.0, s1), (3.0, 8.0, s2), (8.0, 10.8, s3),
            (10.8, 13.2, lambda im, d, u, o: cta(im, d, u, *cta_t))]

def reel18():
    return mk((["Sopralluogo a", "Busto Arsizio?", "Prepara 3 cose."], [CREAM, CREAM, AMBER], 108), "Così è tutto più semplice.",
              ["Tieni a", "portata di mano"], [("Libretto d'impianto", "Quello della caldaia"), ("Targa CURIT", "Il codice dell'impianto termico"), ("Dati catastali", "Dell'immobile")],
              "Il tecnico misura e controlla tutto.",
              (["Varese e", "provincia."], 140), ["Busto, Gallarate, Samarate, Olgiate", "Sopralluogo incluso nel prezzo", "APE firmato digitalmente"],
              ("Sei pronto?", "calcola il prezzo APE", "Link in bio"))

def reel19():
    return mk((["Affitti casa a", "Monza?", "Parti dall'APE."], [CREAM, CREAM, AMBER], 112), "Serve per ogni nuovo contratto.",
              ["Prima di", "firmare"], [("Nuovo contratto", "L'APE è necessario"), ("Rinnovo tacito", "Serve un APE valida"), ("APE scaduta", "Va rifatta")],
              "Vale al massimo 10 anni.",
              (["Monza e", "Brianza."], 140), ["Monza, Carate Brianza", "Sopralluogo incluso nel prezzo", "Prezzo chiaro prima di pagare"],
              ("Affitti casa?", "calcola l'APE", "Link in bio"))

reels.REELS.update({"18": reel18, "19": reel19})

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stories":
        here = os.path.dirname(os.path.abspath(__file__))
        src = open(os.path.join(here, "static.py")).read().split("# ===== Carosello A")[0]
        src = src.replace('OUT = "/home/claude/ape/week1"', 'OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w8")')
        g = {"__file__": os.path.abspath(__file__)}
        os.makedirs(os.path.join(here, "..", "w8"), exist_ok=True)
        exec(src, g)
        st = g["story"]
        st("S20_varese_sopralluogo", [("Libretto e", CREAM), ("targa CURIT", AMBER)], ["Tienili pronti per il", "sopralluogo."])
        st("S21_monza_affitto", [("Affitti a", CREAM), ("Monza?", AMBER)], ["Per ogni nuovo contratto", "serve l'APE."])
    else:
        key = sys.argv[2]
        scenes = reels.REELS[key]()
        dur = scenes[-1][1]
        if mode == "stills":
            os.makedirs("/tmp/stills", exist_ok=True)
            for t in [float(x) for x in sys.argv[3].split(",")]:
                frame(scenes, t).save(f"/tmp/stills/r{key}_{t}.png")
        else:
            out = sys.argv[3]; tmp = out.replace(".mp4", ".tmp.mp4")
            p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                  "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                                  "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
            for i in range(int(dur * FPS)):
                p.stdin.write(frame(scenes, i / FPS).tobytes())
            p.stdin.close()
            if p.wait() == 0: os.rename(tmp, out)

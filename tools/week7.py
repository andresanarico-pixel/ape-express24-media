"""Settimana 7: reel 15 (Varese prov., annuncio e classe energetica), reel 16 (Milano, APE urgente 48 ore), reel 17 (Varese prov., nuova costruzione) + stories.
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

def reel15():
    return mk((["Annuncio casa", "a Gallarate?", "Serve la classe."], [CREAM, CREAM, AMBER], 112), "Nell'annuncio va indicata.",
              ["Prima di", "pubblicare"], [("Classe energetica", "Va indicata nell'annuncio"), ("APE valido", "Max 10 anni dalla registrazione"), ("Sopralluogo", "Obbligatorio, di un tecnico accreditato")],
              "Meglio averlo pronto prima.",
              (["Varese e", "provincia."], 140), ["Gallarate, Busto, Cardano, Cairate", "Sopralluogo incluso nel prezzo", "APE firmato digitalmente"],
              ("Il tuo APE", "prezzo chiaro subito", "Link in bio"))

def reel16():
    return mk((["Rogito vicino", "a Milano?", "APE in 48 ore."], [CREAM, CREAM, AMBER], 118), "Opzione urgente, dal sopralluogo.",
              ["Tre tempi", "a scelta"], [("Standard", "5 giorni lavorativi"), ("Priority", "3 giorni lavorativi"), ("Urgente", "48 ore dal sopralluogo")],
              "Il prezzo sale con l'urgenza.",
              (["Milano e", "hinterland."], 130), ["Centro, ovest, est, hinterland", "Rho, Lainate, Legnano, Saronno", "Prezzo chiaro prima di pagare"],
              ("Hai fretta?", "scegli i tempi online", "Link in bio"))

def reel17():
    return mk((["Casa nuova o", "ristrutturata", "a Varese?"], [CREAM, CREAM, AMBER], 112), "Controlla se serve l'APE.",
              ["Quando", "serve"], [("Nuova costruzione", "L'APE è obbligatorio"), ("Ristrutturazione", "Oltre il 25% dell'involucro"), ("Lavori fatti", "Possono far decadere il vecchio APE")],
              "Verifica con il tuo tecnico.",
              (["Varese e", "provincia."], 140), ["Cassano Magnago, Samarate, Olgiate", "Un tecnico accreditato da te", "APE registrato al catasto energetico"],
              ("Nuovi lavori?", "calcola il prezzo APE", "Link in bio"))

reels.REELS.update({"15": reel15, "16": reel16, "17": reel17})

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stories":
        here = os.path.dirname(os.path.abspath(__file__))
        src = open(os.path.join(here, "static.py")).read().split("# ===== Carosello A")[0]
        src = src.replace('OUT = "/home/claude/ape/week1"', 'OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w7")')
        g = {"__file__": os.path.abspath(__file__)}
        os.makedirs(os.path.join(here, "..", "w7"), exist_ok=True)
        exec(src, g)
        st = g["story"]
        st("S17_gallarate_annuncio", [("Annuncio a", CREAM), ("Gallarate?", AMBER)], ["Indica la classe energetica.", "apexpress24.it/configuratore"])
        st("S18_milano_48ore", [("Milano:", CREAM), ("APE in 48 ore", AMBER)], ["Opzione urgente dal sopralluogo.", "apexpress24.it/configuratore"])
        st("S19_varese_nuova", [("Casa nuova a", CREAM), ("Varese?", AMBER)], ["Controlla se serve l'APE.", "apexpress24.it/configuratore"])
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

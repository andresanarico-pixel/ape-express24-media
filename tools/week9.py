"""Settimana 9: reel 20 (Milano agenzie), 21 (Varese fattori prezzo), 22 (Como rogito) + stories.
Uso: python3 tools/week9.py stills 20 1,5,9,11 | video 20 out.mp4 | stories
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from reels import *
import reels
from week8 import mk

def reel20():
    return mk((["Agenzia a Milano?", "APE prima", "dell'annuncio."], [CREAM, CREAM, AMBER], 104), "Così non perdi tempo.",
              ["Prima di", "pubblicare"], [("Annuncio", "Va indicata la classe"), ("Vendita", "L'APE serve al rogito"), ("Affitto", "Serve per il contratto")],
              "Prezzo chiaro prima di pagare.",
              (["Milano e", "hinterland."], 140), ["Milano, Rho, Lainate, Arese, Pero", "Sopralluogo incluso nel prezzo", "APE firmato digitalmente"],
              ("Sei un'agenzia?", "calcola l'APE", "Link in bio"))

def reel21():
    return mk((["Perché l'APE", "costa di più?", "Ecco i 3 motivi."], [CREAM, CREAM, AMBER], 108), "A Varese e provincia.",
              ["Cosa cambia", "il prezzo"], [("Superficie", "Più m², prezzo più alto"), ("Urgenza", "Priority 3 giorni, urgente 48 ore"), ("Oltre 500 m²", "Preventivo personalizzato")],
              "Lo vedi online prima di pagare.",
              (["Varese e", "provincia."], 140), ["Cassano Magnago, Cairate, Olgiate", "Sopralluogo incluso nel prezzo", "APE firmato digitalmente"],
              ("Vuoi il prezzo?", "calcola l'APE", "Link in bio"))

def reel22():
    return mk((["Vendi casa a", "Como?", "L'APE ti serve."], [CREAM, CREAM, AMBER], 112), "Meglio non arrivare tardi al rogito.",
              ["Cosa", "sapere"], [("Vendita", "L'APE serve al rogito"), ("Validità", "Massimo 10 anni"), ("Tempi", "5 giorni lavorativi dal sopralluogo")],
              "Con priority 3 giorni, urgente 48 ore.",
              (["Como e", "dintorni."], 140), ["Sopralluogo di un tecnico accreditato", "Incluso nel prezzo", "APE firmato digitalmente"],
              ("Vendi casa?", "calcola l'APE", "Link in bio"))

reels.REELS.update({"20": reel20, "21": reel21, "22": reel22})

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stories":
        here = os.path.dirname(os.path.abspath(__file__))
        src = open(os.path.join(here, "static.py")).read().split("# ===== Carosello A")[0]
        src = src.replace('OUT = "/home/claude/ape/week1"', 'OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w9")')
        g = {"__file__": os.path.abspath(__file__)}
        os.makedirs(os.path.join(here, "..", "w9"), exist_ok=True)
        exec(src, g)
        st = g["story"]
        st("S22_milano_agenzie", [("Agenzia a", CREAM), ("Milano?", AMBER)], ["APE pronto prima", "dell'annuncio."])
        st("S23_varese_prezzo", [("Prezzo APE", CREAM), ("a Varese", AMBER)], ["Lo vedi online", "prima di pagare."])
        st("S24_como_rogito", [("Rogito", CREAM), ("a Como?", AMBER)], ["Prepara l'APE", "in tempo."])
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

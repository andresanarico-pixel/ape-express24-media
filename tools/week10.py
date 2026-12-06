"""Settimana 10: reel 23 (Milano esempio 90 mq), 24 (Varese compri casa), 25 (Monza sopralluogo) + stories.
Uso: python3 tools/week10.py stills 23 1,5,9,11 | video 23 out.mp4 | stories
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from reels import *
import reels
from week8 import mk

def reel23():
    return mk((["90 m² a Milano?", "Quanto costa", "l'APE?"], [CREAM, CREAM, AMBER], 108), "Un esempio con i numeri veri.",
              ["Il conto", "completo"], [("99 € + IVA", "Fino a 99 m² (120,78 €)"), ("+ 10 € CENED", "Contributo, senza IVA"), ("Totale 130,78 €", "Sopralluogo incluso")],
              "Il prezzo sale con superficie e urgenza.",
              (["Milano e", "hinterland."], 140), ["Milano, Rho, Legnano, Saronno", "Sopralluogo incluso nel prezzo", "Prezzo chiaro prima di pagare"],
              ("Il tuo prezzo?", "calcola l'APE", "Link in bio"))

def reel24():
    return mk((["Compri casa", "a Varese?", "Chiedi l'APE."], [CREAM, CREAM, AMBER], 112), "Al rogito serve. Meglio saperlo prima.",
              ["Domande da", "fare al venditore"], [("C'è l'APE?", "Serve per la vendita"), ("È ancora valida?", "Massimo 10 anni"), ("Dopo i lavori?", "Può decadere prima")],
              "Se manca, si richiede online.",
              (["Varese e", "provincia."], 140), ["Gallarate, Busto, Cassano Magnago", "Sopralluogo incluso nel prezzo", "APE firmato digitalmente"],
              ("Manca l'APE?", "calcola il prezzo", "Link in bio"))

def reel25():
    return mk((["APE a Monza", "senza visita?", "Non esiste."], [CREAM, CREAM, AMBER], 112), "Il sopralluogo è obbligatorio.",
              ["Cosa fa il", "tecnico"], [("Misura", "Superfici e volumi"), ("Controlla", "Impianto e infissi"), ("Verifica", "I dati catastali")],
              "Sempre incluso nel prezzo.",
              (["Monza e", "Brianza."], 140), ["Monza, Carate Brianza", "Tecnico accreditato", "APE firmato digitalmente"],
              ("Serve l'APE?", "calcola il prezzo", "Link in bio"))

reels.REELS.update({"23": reel23, "24": reel24, "25": reel25})

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stories":
        here = os.path.dirname(os.path.abspath(__file__))
        src = open(os.path.join(here, "static.py")).read().split("# ===== Carosello A")[0]
        src = src.replace('OUT = "/home/claude/ape/week1"', 'OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w10")')
        g = {"__file__": os.path.abspath(__file__)}
        os.makedirs(os.path.join(here, "..", "w10"), exist_ok=True)
        exec(src, g)
        st = g["story"]
        st("S25_milano_90mq", [("90 m² a", CREAM), ("Milano?", AMBER)], ["Totale 130,78 €", "IVA e CENED inclusi."])
        st("S26_varese_compri", [("Compri casa?", CREAM), ("Chiedi l'APE.", AMBER)], ["Al rogito serve:", "controlla che sia valida."])
        st("S27_monza_visita", [("Niente APE", CREAM), ("senza visita.", AMBER)], ["Sopralluogo obbligatorio", "e incluso nel prezzo."])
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

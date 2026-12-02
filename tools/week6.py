"""Settimana 6: reel 12 (Varese, affitto/locatore), reel 13 (Milano, CURIT/caldaia), reel 14 (Como, esempio prezzo 200 mq) + stories.
Uso: python3 tools/week5.py stills 9 1,5,9,11 | video 9 out.mp4 | stories
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from reels import *
import reels
from week4 import cards
from week5 import checks


# Reel 12 - Varese, locatore
def r12_s1(im, d, t, o):
    brand(d, o)
    head(d, ["Affitti casa", "a Varese?", "Occhio all'APE."], t, 0.0, o, colors=[CREAM, CREAM, AMBER], size=120, y=360)
    T(d, LEFT, 960 + rise(t, 1.0, 40), "Per il nuovo contratto.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.0) * o)
def r12_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Da locatore", "controlla"], u, 0.0, o, size=120, y=340)
    cards(d, u, o, [("Nuovo contratto", "Serve un APE valido"), ("Rinnovo tacito", "Anche qui l'APE deve essere valida"), ("Scadenza", "Max 10 anni dalla registrazione")])
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Meglio verificare prima di firmare.", font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)
def r12_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Varese e", "provincia."], u, 0.0, o, size=140, y=340)
    checks(d, u, o, ["Gallarate, Busto, Samarate, Olgiate", "Sopralluogo incluso nel prezzo", "APE firmato digitalmente"])
def reel12():
    return [(0, 3.0, r12_s1), (3.0, 8.0, r12_s2), (8.0, 10.8, r12_s3),
            (10.8, 13.2, lambda im, d, u, o: cta(im, d, u, "Affitti casa?", "calcola il prezzo", "Link in bio"))]

# Reel 13 - Milano, CURIT/caldaia
def r13_s1(im, d, t, o):
    brand(d, o)
    head(d, ["Sopralluogo", "a Milano:", "la caldaia?"], t, 0.0, o, colors=[CREAM, CREAM, AMBER], size=125, y=360)
    T(d, LEFT, 960 + rise(t, 1.0, 40), "Tieni pronti questi dati.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.0) * o)
def r13_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Prepara per", "il tecnico"], u, 0.0, o, size=120, y=340)
    cards(d, u, o, [("Libretto impianto", "Dell'impianto termico"), ("Targa CURIT", "Catasto regionale impianti"), ("Dati catastali", "Visura o planimetria")])
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Il sopralluogo va più liscio.", font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)
def r13_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Milano e", "hinterland."], u, 0.0, o, size=130, y=340)
    checks(d, u, o, ["Rho, Lainate, Legnano, Saronno", "Standard 5 giorni lavorativi", "Prezzo chiaro prima di pagare"])
def reel13():
    return [(0, 3.0, r13_s1), (3.0, 8.0, r13_s2), (8.0, 10.8, r13_s3),
            (10.8, 13.2, lambda im, d, u, o: cta(im, d, u, "Preventivo APE", "online in pochi clic", "Link in bio"))]

# Reel 14 - Como, esempio 200 mq
def r14_s1(im, d, t, o):
    brand(d, o)
    head(d, ["APE a Como:", "casa da 200 m²", "quanto costa?"], t, 0.0, o, colors=[AMBER, CREAM, CREAM], size=105, y=360)
    T(d, LEFT, 960 + rise(t, 1.0, 40), "Il conto, passo per passo.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.0) * o)
def r14_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Esempio", "200 m²"], u, 0.0, o, size=125, y=340)
    cards(d, u, o, [("169 € + IVA", "Fascia 200-299 m²"), ("+ 10 €", "Contributo CENED, senza IVA"), ("= 216,18 €", "Totale, sopralluogo incluso")])
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Il prezzo sale con i metri.", font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)
def r14_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Como e", "dintorni."], u, 0.0, o, size=140, y=340)
    checks(d, u, o, ["Un tecnico accreditato da te", "Standard 5 giorni lavorativi", "APE registrato al catasto energetico"])
def reel14():
    return [(0, 3.0, r14_s1), (3.0, 8.0, r14_s2), (8.0, 10.8, r14_s3),
            (10.8, 13.2, lambda im, d, u, o: cta(im, d, u, "Il tuo prezzo", "prima di pagare", "Link in bio"))]

reels.REELS.update({"12": reel12, "13": reel13, "14": reel14})

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stories":
        here = os.path.dirname(os.path.abspath(__file__))
        src = open(os.path.join(here, "static.py")).read().split("# ===== Carosello A")[0]
        src = src.replace('OUT = "/home/claude/ape/week1"', 'OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w6")')
        g = {"__file__": os.path.abspath(__file__)}
        os.makedirs(os.path.join(here, "..", "w6"), exist_ok=True)
        exec(src, g)
        st = g["story"]
        st("S14_varese_affitto", [("Affitti a", CREAM), ("Varese?", AMBER)], ["Serve l'APE per il nuovo contratto.", "apexpress24.it/configuratore"])
        st("S15_milano_caldaia", [("Libretto e", CREAM), ("targa CURIT", AMBER)], ["Pronti per il sopralluogo.", "apexpress24.it/configuratore"])
        st("S16_como_200mq", [("Como, 200 m²:", CREAM), ("216,18 €", AMBER)], ["IVA e contributo CENED inclusi.", "apexpress24.it/configuratore"])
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

"""Settimana 5: reel 9 (Varese, notaio), reel 10 (Milano, migliorare la classe), reel 11 (Monza, esempio prezzo) + stories.
Uso: python3 tools/week5.py stills 9 1,5,9,11 | video 9 out.mp4 | stories
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from reels import *
import reels
from week4 import cards

def checks(d, u, o, items, y0=720):
    for i, s in enumerate(items):
        t0 = 0.6 + i * 0.4
        a = ap(u, t0) * o
        yy = y0 + i * 170 + rise(u, t0, 40)
        R(d, (LEFT, yy, W - LEFT, yy + 140), 22, CARD2, a)
        if a > 0.05: check(d, LEFT + 32, yy + 32, 76, a)
        ff = fit(s, "Inter-Bold", 40, 700)
        T(d, LEFT + 140, yy + 70 - ff.size // 2 - 4, s, ff, CREAM, a)

# Reel 9 - Varese, notaio
def r9_s1(im, d, t, o):
    brand(d, o)
    head(d, ["Dal notaio", "senza APE?", "Meglio di no."], t, 0.0, o, colors=[CREAM, AMBER, CREAM], size=125, y=360)
    T(d, LEFT, 960 + rise(t, 1.0, 40), "Vendi casa a Varese?", font("Inter-SemiBold", 52), SOFT, ap(t, 1.0) * o)
def r9_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Prima del", "rogito"], u, 0.0, o, size=120, y=340)
    cards(d, u, o, [("1. Ordina l'APE", "Online, prezzo chiaro subito"), ("2. Sopralluogo", "Un tecnico accreditato da te"), ("3. Ricevi il file", "Firmato digitalmente")])
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Al rogito l'APE serve.", font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)
def r9_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Varese e", "provincia."], u, 0.0, o, size=140, y=340)
    checks(d, u, o, ["Gallarate, Busto Arsizio, Saronno", "Standard 5 giorni lavorativi", "Urgente in 48 ore"])
def reel9():
    return [(0, 3.0, r9_s1), (3.0, 8.0, r9_s2), (8.0, 10.8, r9_s3),
            (10.8, 13.2, lambda im, d, u, o: cta(im, d, u, "Prima del rogito", "calcola il prezzo", "Link in bio"))]

# Reel 10 - Milano, migliorare la classe
def r10_s1(im, d, t, o):
    brand(d, o)
    head(d, ["Classe energetica", "bassa a Milano?", "Si può migliorare."], t, 0.0, o, colors=[CREAM, CREAM, AMBER], size=105, y=360)
    T(d, LEFT, 960 + rise(t, 1.0, 40), "3 interventi da valutare.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.0) * o)
def r10_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Dove si", "guadagna classe"], u, 0.0, o, size=110, y=340)
    cards(d, u, o, [("Infissi", "Meno dispersioni dalle finestre"), ("Isolamento", "Pareti, tetto, cappotto"), ("Impianto", "Caldaia e regolazione")])
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Ogni casa è un caso a sé.", font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)
def r10_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Poi aggiorna", "l'APE."], u, 0.0, o, size=125, y=340)
    checks(d, u, o, ["Sopralluogo incluso", "Firma digitale, PDF e .p7m", "Centro, ovest, est e hinterland"])
def reel10():
    return [(0, 3.0, r10_s1), (3.0, 8.0, r10_s2), (8.0, 10.8, r10_s3),
            (10.8, 13.2, lambda im, d, u, o: cta(im, d, u, "Dopo i lavori", "nuovo APE", "Prezzo chiaro prima di pagare"))]

# Reel 11 - Monza e Brianza, esempio 120 mq
def r11_s1(im, d, t, o):
    brand(d, o)
    head(d, ["APE a Monza:", "120 m² quanto", "costa?"], t, 0.0, o, colors=[AMBER, CREAM, CREAM], size=125, y=360)
    T(d, LEFT, 960 + rise(t, 1.0, 40), "Facciamo il conto.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.0) * o)
def r11_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Esempio", "120 m²"], u, 0.0, o, size=125, y=340)
    cards(d, u, o, [("119 € + IVA", "Fascia 100-149 m²"), ("+ 10 €", "Contributo CENED, senza IVA"), ("= 155,18 €", "Totale, sopralluogo incluso")])
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Più metri, prezzo più alto.", font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)
def r11_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Monza e", "Brianza."], u, 0.0, o, size=140, y=340)
    checks(d, u, o, ["Carate Brianza e dintorni", "Standard 5 giorni lavorativi", "APE registrato al catasto energetico"])
def reel11():
    return [(0, 3.0, r11_s1), (3.0, 8.0, r11_s2), (8.0, 10.8, r11_s3),
            (10.8, 13.2, lambda im, d, u, o: cta(im, d, u, "Il tuo prezzo", "in pochi clic", "Calcola il preventivo online"))]

reels.REELS.update({"9": reel9, "10": reel10, "11": reel11})

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stories":
        here = os.path.dirname(os.path.abspath(__file__))
        src = open(os.path.join(here, "static.py")).read().split("# ===== Carosello A")[0]
        src = src.replace('OUT = "/home/claude/ape/week1"', 'OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w5")')
        g = {"__file__": os.path.abspath(__file__)}
        os.makedirs(os.path.join(here, "..", "w5"), exist_ok=True)
        exec(src, g)
        st = g["story"]
        st("S12_notaio", [("Rogito fissato?", CREAM), ("Porta l'APE.", AMBER)], ["Ordinalo online prima.", "Prezzo chiaro prima di pagare."])
        st("S13_monza", [("Monza e", CREAM), ("Brianza", AMBER)], ["Es. 120 m²: 155,18 € totali.", "Sopralluogo incluso."])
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

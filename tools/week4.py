"""Settimana 4: reel 7 (Milano, ristrutturazione), reel 8 (Como, sopralluogo) + stories.
Uso: python3 tools/week4.py stills 7 1,5,9,11 | video 7 out.mp4 | stories
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from reels import *
import reels

def cards(d, u, o, items, y0=640, step=230, h=190, fillc=None):
    for i, (a, b) in enumerate(items):
        t0 = 0.5 + i * 0.5
        al = ap(u, t0) * o
        yy = y0 + i * step + rise(u, t0, 50)
        bgc = CREAM
        R(d, (LEFT, yy, W - LEFT, yy + h), 28, bgc, al)
        if al > 0.8:
            T(d, LEFT + 40, yy + 28, a, fit(a, "Inter-Black", 54, 900), GREEN, 1, bgc)
            T(d, LEFT + 40, yy + 105, b, fit(b, "Inter-SemiBold", 38, 900), DARK, 1, bgc)

def r7_s1(im, d, t, o):
    brand(d, o)
    head(d, ["Ristrutturi", "a Milano?", "Occhio all'APE."], t, 0.0, o, colors=[CREAM, CREAM, AMBER], size=125, y=360)
    T(d, LEFT, 960 + rise(t, 1.2, 40), "I lavori possono cambiarla.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.2) * o)

def r7_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Cosa succede", "dopo i lavori"], u, 0.0, o, size=110, y=340)
    cards(d, u, o, [("1. Cambi qualcosa", "Infissi, impianto, isolamento"), ("2. Cambia la resa", "La prestazione energetica"), ("3. L'APE decade", "Prima dei 10 anni")])
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Dopo i lavori, rifalla.", font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)

def r7_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Rifai l'APE", "senza stress."], u, 0.0, o, size=125, y=340)
    items = ["Sopralluogo incluso", "Firma digitale, PDF e .p7m", "Standard 5 giorni, urgente 48 ore"]
    for i, s in enumerate(items):
        t0 = 0.6 + i * 0.4
        a = ap(u, t0) * o
        yy = 720 + i * 170 + rise(u, t0, 40)
        R(d, (LEFT, yy, W - LEFT, yy + 140), 22, CARD2, a)
        if a > 0.05: check(d, LEFT + 32, yy + 32, 76, a)
        ff = fit(s, "Inter-Bold", 40, 700)
        T(d, LEFT + 140, yy + 70 - ff.size // 2 - 4, s, ff, CREAM, a)
    T(d, LEFT, 1340 + rise(u, 2.0, 40), "Centro, ovest, est e hinterland", font("Inter-Bold", 44), AMBER, ap(u, 2.0) * o)

def reel7():
    return [(0, 3.6, r7_s1), (3.6, 8.6, r7_s2), (8.6, 11.4, r7_s3),
            (11.4, 13.8, lambda im, d, u, o: cta(im, d, u, "Dopo i lavori", "nuovo APE", "Prezzo chiaro prima di pagare"))]

def r8_s1(im, d, t, o):
    brand(d, o)
    head(d, ["APE a Como?", "Il tecnico", "viene da te."], t, 0.0, o, colors=[AMBER, CREAM, CREAM], size=125, y=360)
    T(d, LEFT, 960 + rise(t, 1.2, 40), "Ecco cosa tenere pronto.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.2) * o)

def r8_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Prima del", "sopralluogo"], u, 0.0, o, size=120, y=340)
    cards(d, u, o, [("Dati catastali", "Foglio, particella, subalterno"), ("Libretto impianto", "E targa CURIT della caldaia"), ("Accesso ai locali", "Il tecnico misura le superfici")])
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Meno intoppi, APE più veloce.", font("Inter-SemiBold", 44), AMBER, ap(u, 2.3) * o)

def r8_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Como e", "dintorni."], u, 0.0, o, size=140, y=340)
    for i, s in enumerate(["Sopralluogo incluso", "APE firmato digitalmente", "Registrato al catasto energetico"]):
        t0 = 0.6 + i * 0.4
        a = ap(u, t0) * o
        yy = 720 + i * 170 + rise(u, t0, 40)
        R(d, (LEFT, yy, W - LEFT, yy + 140), 22, CARD2, a)
        if a > 0.05: check(d, LEFT + 32, yy + 32, 76, a)
        ff = fit(s, "Inter-Bold", 40, 700)
        T(d, LEFT + 140, yy + 70 - ff.size // 2 - 4, s, ff, CREAM, a)

def reel8():
    return [(0, 3.4, r8_s1), (3.4, 8.4, r8_s2), (8.4, 11.0, r8_s3),
            (11.0, 13.4, lambda im, d, u, o: cta(im, d, u, "Il tuo prezzo", "in pochi clic", "Calcola il preventivo online"))]

reels.REELS.update({"7": reel7, "8": reel8})

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stories":
        src = open(os.path.join(os.path.dirname(__file__), "static.py")).read().split("# ===== Carosello A")[0]
        src = src.replace('OUT = "/home/claude/ape/week1"', 'OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w4")')
        g = {"__file__": os.path.abspath(__file__)}
        os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w4"), exist_ok=True)
        exec(src, g)
        st = g["story"]
        st("S10_lavori", [("Fai lavori?", CREAM), ("L'APE può", CREAM), ("decadere.", AMBER)], ["Se cambia la prestazione", "energetica dell'edificio."])
        st("S11_como", [("Como e", CREAM), ("dintorni", AMBER)], ["Sopralluogo a casa tua.", "Prezzo chiaro prima di pagare."])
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

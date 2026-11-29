"""Settimana 3: reel 5 (Milano, prezzi), reel 6 (Varese, tempi) + stories.
Uso: python3 tools/week3.py stills 5 1,5,9,11 | video 5 out.mp4 | stories
"""
import os, sys, math, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from reels import *
import reels

def rows_price(d, u, o, rows, y0=640):
    for i, (a, b) in enumerate(rows):
        t0 = 0.5 + i * 0.45
        a_ = ap(u, t0) * o
        yy = y0 + i * 150 + rise(u, t0, 40)
        R(d, (LEFT, yy, W - LEFT, yy + 124), 24, CREAM, a_)
        if a_ > 0.8:
            T(d, LEFT + 36, yy + 32, a, font("Inter-Bold", 48), DARK, 1, CREAM)
            d.text((W - LEFT - 36, yy + 62), b, font=font("Inter-Black", 56), fill=GREEN, anchor="rm")

def r5_s1(im, d, t, o):
    brand(d, o)
    head(d, ["Quanto costa", "un APE a", "Milano?"], t, 0.0, o, colors=[CREAM, CREAM, AMBER], size=130, y=360)
    T(d, LEFT, 960 + rise(t, 1.2, 40), "Dipende dai metri quadri.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.2) * o)

def r5_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Prezzo per", "superficie"], u, 0.0, o, size=120, y=340)
    rows_price(d, u, o, [("Fino a 99 m²", "99 €"), ("100 – 149 m²", "119 €"), ("150 – 199 m²", "139 €"), ("200 – 299 m²", "169 €")], y0=680)
    T(d, LEFT, 1330 + rise(u, 2.4, 30), "+ IVA 22% e 10 € contributo CENED", font("Inter-SemiBold", 40), SOFT, ap(u, 2.4) * o)
    T(d, LEFT, 1395 + rise(u, 2.6, 30), "Oltre i 300 m² vedi il preventivatore", font("Inter-SemiBold", 40), SOFT, ap(u, 2.6) * o)

def r5_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Sopralluogo", "incluso."], u, 0.0, o, size=130, y=340)
    items = ["Tecnico accreditato a casa tua", "APE firmato digitalmente", "Registrato al catasto energetico"]
    for i, s in enumerate(items):
        t0 = 0.6 + i * 0.4
        a = ap(u, t0) * o
        yy = 720 + i * 170 + rise(u, t0, 40)
        R(d, (LEFT, yy, W - LEFT, yy + 140), 22, CARD2, a)
        if a > 0.05: check(d, LEFT + 32, yy + 32, 76, a)
        ff = fit(s, "Inter-Bold", 40, 700)
        T(d, LEFT + 140, yy + 70 - ff.size // 2 - 4, s, ff, CREAM, a)
    T(d, LEFT, 1340 + rise(u, 2.0, 40), "Rho, Legnano, Saronno, Lainate...", font("Inter-Bold", 44), AMBER, ap(u, 2.0) * o)

def reel5():
    return [(0, 3.6, r5_s1), (3.6, 8.6, r5_s2), (8.6, 11.4, r5_s3),
            (11.4, 13.8, lambda im, d, u, o: cta(im, d, u, "Il tuo prezzo", "in pochi clic", "Prezzo chiaro prima di pagare"))]

def r6_s1(im, d, t, o):
    brand(d, o)
    head(d, ["Hai fretta?", "APE a Varese", "e provincia."], t, 0.0, o, colors=[CREAM, AMBER, CREAM], size=125, y=360)
    T(d, LEFT, 960 + rise(t, 1.2, 40), "Scegli tu i tempi.", font("Inter-SemiBold", 52), SOFT, ap(t, 1.2) * o)

def r6_s2(im, d, u, o):
    brand(d, o)
    head(d, ["Dal sopralluogo", "del tecnico:"], u, 0.0, o, size=110, y=340)
    opts = [("Standard", "5 giorni", "lavorativi"), ("Priority", "3 giorni", "lavorativi"), ("Urgente", "48 ore", "")]
    for i, (n, big, sm) in enumerate(opts):
        t0 = 0.6 + i * 0.5
        a = ap(u, t0) * o
        yy = 640 + i * 250 + rise(u, t0, 50)
        R(d, (LEFT, yy, W - LEFT, yy + 210), 28, CREAM if i < 2 else AMBER, a)
        if a > 0.8:
            bgc = CREAM if i < 2 else AMBER
            T(d, LEFT + 40, yy + 28, n, font("Inter-Bold", 44), DARK, 1, bgc)
            if sm: T(d, LEFT + 40, yy + 100, sm, font("Inter-Regular", 38), DARK, 1, bgc)
            d.text((W - LEFT - 40, yy + 105), big, font=font("Inter-Black", 84), fill=GREEN if i < 2 else DARK, anchor="rm")
    T(d, LEFT, 1420 + rise(u, 2.3, 30), "Il prezzo sale con l'urgenza.", font("Inter-SemiBold", 42), SOFT, ap(u, 2.3) * o)

def r6_s3(im, d, u, o):
    brand(d, o)
    head(d, ["Vicino a te."], u, 0.0, o, size=140, y=340)
    towns = ["Gallarate", "Busto Arsizio", "Cassano Magnago", "Samarate", "Cairate", "Olgiate"]
    for i, s in enumerate(towns):
        t0 = 0.5 + i * 0.25
        a = ap(u, t0) * o
        col, row = i % 2, i // 2
        x0 = LEFT + col * 466; yy = 600 + row * 150 + rise(u, t0, 30)
        R(d, (x0, yy, x0 + 446, yy + 120), 60, CARD2, a)
        if a > 0.8:
            d.text((x0 + 223, yy + 60), s, font=fit(s, "Inter-Bold", 40, 400), fill=CREAM, anchor="mm")
    T(d, LEFT, 1160 + rise(u, 2.2, 30), "e tutta la provincia di Varese", font("Inter-SemiBold", 44), AMBER, ap(u, 2.2) * o)

def reel6():
    return [(0, 3.4, r6_s1), (3.4, 8.2, r6_s2), (8.2, 11.0, r6_s3),
            (11.0, 13.4, lambda im, d, u, o: cta(im, d, u, "Scegli i tempi", "nel preventivo", "Calcola il prezzo online"))]

reels.REELS.update({"5": reel5, "6": reel6})

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stories":
        src = open(os.path.join(os.path.dirname(__file__), "static.py")).read().split("# ===== Carosello A")[0]
        src = src.replace('OUT = "/home/claude/ape/week1"', 'OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else ".", "..", "w3")')
        g = {"__file__": os.path.abspath(__file__)}
        exec(src, g)
        st = g["story"]
        st("S7_milano", [("Milano ovest?", CREAM), ("Ci siamo.", AMBER)], ["Rho, Lainate, Arese, Pero,", "Legnano, Saronno..."])
        st("S8_urgente", [("APE urgente?", CREAM), ("48 ore.", AMBER)], ["Dal sopralluogo del tecnico.", "Scegli l'opzione nel preventivo."])
        st("S9_como_monza", [("Como, Monza", CREAM), ("e Brianza", AMBER)], ["Sopralluogo a casa tua.", "Prezzo chiaro prima di pagare."])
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

import os
from PIL import Image, ImageDraw, ImageFont

# Corrida 2026-12-02: historias (tip calor, ¿cuál te llevas?, cómo comprar).
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, "ig", "2026-12-02")
NAVY, BLUE, SKY, STEEL, YEL = (6, 21, 43), (0, 63, 130), (239, 251, 252), (52, 102, 160), (255, 230, 0)
WHITE, SOFT = (255, 255, 255), (197, 211, 230)
F = lambda name, size: ImageFont.truetype(os.path.join(SITE, "fonts", name), size)
SERIF, BOLD, REG = "Merriweather.ttf", "Lato-Bold.ttf", "Lato-Regular.ttf"
W, H = 1080, 1920
EST = os.path.join(SITE, "img", "estudio", "kit-teclado-y-rat-n-ga")

def center(d, y, text, font, fill):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)

def foto(name, bw, bh):
    f = Image.open(os.path.join(EST, name)).convert("RGB")
    k = max(bw / f.width, bh / f.height)
    f = f.resize((int(f.width * k) + 1, int(f.height * k) + 1), Image.LANCZOS)
    l, t = (f.width - bw) // 2, (f.height - bh) // 2
    return f.crop((l, t, l + bw, t + bh))

def card(img, name, box, r=40):
    x0, y0, x1, y1 = box
    f = foto(name, x1 - x0, y1 - y0)
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, f.width - 1, f.height - 1], radius=r, fill=255)
    img.paste(f, (x0, y0), m)


def fit(name, path, box, r=40):
    x0, y0, x1, y1 = box
    f = Image.open(os.path.join(SITE, path)).convert("RGB")
    bw, bh = x1 - x0, y1 - y0
    k = max(bw / f.width, bh / f.height)
    f = f.resize((int(f.width * k) + 1, int(f.height * k) + 1), Image.LANCZOS)
    l, t = (f.width - bw) // 2, (f.height - bh) // 2
    f = f.crop((l, t, l + bw, t + bh))
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=r, fill=255)
    return f, m
# s1 adelanto del reel
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
center(d, 270, "Nuevo reel en el perfil", F(BOLD, 56), YEL)
center(d, 370, "¿Quién es el gamer", F(SERIF, 80), WHITE)
center(d, 480, "de tu casa?", F(SERIF, 80), WHITE)
card(img, "e1.jpg", (140, 640, W - 140, 1260))
center(d, 1320, "Kit teclado + mouse gamer LED", F(BOLD, 52), WHITE)
center(d, 1400, "$16.990", F(BOLD, 64), YEL)
center(d, 1500, "Mándale esta historia 🎁".replace(" 🎁", ""), F(REG, 48), SOFT)
img.save(os.path.join(OUT, "s1.jpg"), quality=92)

# s2 ideas de regalo de Navidad
img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
center(d, 270, "Regalos de Navidad", F(SERIF, 84), NAVY)
center(d, 385, "¿Cuál le regalas a quién?", F(REG, 50), BLUE)
items = [("img/estudio/micr-fono-condensador/a1.jpg", "Micrófono", "$12.773"),
         ("img/estudio/m11-ventilador-inal-mb/a1.jpg", "Ventilador M11", "$13.990"),
         ("img/estudio/kit-teclado-y-rat-n-ga/e2.jpg", "Kit gamer", "$16.990"),
         ("img/estudio/irrigador-bucal-port-t/e1.jpg", "Irrigador", "$21.990")]
for i, (p, n, pr) in enumerate(items):
    x0 = 90 + (i % 2) * 465; y0 = 490 + (i // 2) * 540
    f, m = fit(n, p, (x0, y0, x0 + 435, y0 + 390)); img.paste(f, (x0, y0), m)
    cx = x0 + 217
    for t, fo, c, yy in ((n, F(BOLD, 44), NAVY, y0 + 405), (pr, F(BOLD, 44), BLUE, y0 + 460)):
        d.text((cx - d.textlength(t, font=fo) / 2, yy), t, font=fo, fill=c)
center(d, 1560, "www.myausel.com", F(BOLD, 52), NAVY)
img.save(os.path.join(OUT, "s2.jpg"), quality=92)

# s3 pregunta frecuente: cuotas
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 280, "¿Se puede en cuotas?", F(SERIF, 84), WHITE)
center(d, 400, "Sí, hasta 6 sin interés", F(BOLD, 60), YEL)
d.rounded_rectangle([100, 540, W - 100, 1260], radius=40, fill=WHITE)
filas = [("Micrófono", "6 x $2.129"), ("Ventilador M11", "6 x $2.332"), ("Kit gamer", "6 x $2.832"), ("Irrigador", "6 x $3.665")]
for i, (n, c) in enumerate(filas):
    y = 600 + i * 165
    d.text((160, y + 20), n, font=F(BOLD, 52), fill=NAVY)
    fo = F(BOLD, 52); d.text((W - 160 - d.textlength(c, font=fo), y + 20), c, font=fo, fill=BLUE)
    if i < 3: d.line([160, y + 130, W - 160, y + 130], fill=SOFT, width=3)
center(d, 1330, "Pago protegido con Mercado Pago", F(BOLD, 50), WHITE)
center(d, 1430, "¿Dudas? Escríbenos por DM", F(BOLD, 52), YEL)
img.save(os.path.join(OUT, "s3.jpg"), quality=92)
print("ok")

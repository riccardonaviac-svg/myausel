import os
from PIL import Image, ImageDraw, ImageFont

# Corrida 2026-12-06: historias (adelanto reel irrigador, regalos bajo $22.000, preguntas frecuentes).
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, "ig", "2026-12-06")
NAVY, BLUE, SKY, STEEL, YEL = (6, 21, 43), (0, 63, 130), (239, 251, 252), (52, 102, 160), (255, 230, 0)
WHITE, SOFT = (255, 255, 255), (197, 211, 230)
F = lambda name, size: ImageFont.truetype(os.path.join(SITE, "fonts", name), size)
SERIF, BOLD, REG = "Merriweather.ttf", "Lato-Bold.ttf", "Lato-Regular.ttf"
W, H = 1080, 1920
EST = os.path.join(SITE, "img", "estudio", "irrigador-bucal-port-t")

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
center(d, 370, "¿Usas frenillos?", F(SERIF, 80), WHITE)
center(d, 480, "Esto es para ti", F(SERIF, 80), WHITE)
card(img, "e1.jpg", (140, 640, W - 140, 1260))
center(d, 1320, "Irrigador bucal inalámbrico, 4 boquillas", F(BOLD, 46), WHITE)
center(d, 1400, "$21.990", F(BOLD, 64), YEL)
center(d, 1500, "Mándasela a quien anda con frenillos", F(REG, 44), SOFT)
img.save(os.path.join(OUT, "s1.jpg"), quality=92)

# s2 regalos de Navidad bajo $22.000
img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
center(d, 270, "Regalos de Navidad", F(SERIF, 86), NAVY)
center(d, 390, "por menos de $22.000", F(BOLD, 60), BLUE)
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

# s3 pregunta frecuente: cuotas y pago
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 280, "¿Puedo pagar", F(SERIF, 86), WHITE)
center(d, 390, "en cuotas?", F(SERIF, 86), WHITE)
center(d, 520, "Sí", F(BOLD, 90), YEL)
d.rounded_rectangle([100, 680, W - 100, 1280], radius=40, fill=WHITE)
pts = [("Hasta 6 cuotas sin interés",), ("Pago protegido",), ("Envío a todo Chile",)]
SUB = ["", "con Mercado Pago", ""]
for i, (t,) in enumerate(pts):
    y = 730 + i * 180
    d.ellipse([160, y + 20, 260, y + 120], fill=YEL)
    d.line([185, y + 72, 205, y + 95, 238, y + 45], fill=NAVY, width=10)
    if SUB[i]:
        d.text((300, y + 18), t, font=F(BOLD, 48), fill=NAVY); d.text((300, y + 78), SUB[i], font=F(REG, 40), fill=BLUE)
    else:
        d.text((300, y + 42), t, font=F(BOLD, 48), fill=NAVY)
    if i < 2: d.line([160, y + 160, W - 160, y + 160], fill=SOFT, width=3)
center(d, 1360, "Compra en www.myausel.com", F(BOLD, 52), WHITE)
center(d, 1450, "¿Dudas? Escríbenos por DM", F(BOLD, 52), YEL)
img.save(os.path.join(OUT, "s3.jpg"), quality=92)
print("ok")

import json, os
from PIL import Image, ImageDraw, ImageFont

# Corrida 2026-12-11: historias (adelanto reel micrófono, ¿cuál regalas? Navidad, ¿es seguro comprar?).
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, "ig", "2026-12-11")
NAVY, BLUE, SKY, STEEL, YEL = (6, 21, 43), (0, 63, 130), (239, 251, 252), (52, 102, 160), (255, 230, 0)
WHITE, SOFT, GREEN = (255, 255, 255), (197, 211, 230), (0, 140, 70)
F = lambda name, size: ImageFont.truetype(os.path.join(SITE, "fonts", name), size)
SERIF, BOLD, REG = "Merriweather.ttf", "Lato-Bold.ttf", "Lato-Regular.ttf"
W, H = 1080, 1920
EST = os.path.join(SITE, "img", "estudio")
clp = lambda n: "$" + f"{round(n):,}".replace(",", ".")
prods = json.load(open(os.path.join(SITE, "products.json"), encoding="utf-8"))
P = lambda k: next(p for p in prods if k.lower() in p["nombre"].lower())
MIC = P("micrófono")

def center(d, y, text, font, fill, cx=W / 2):
    d.text((cx - d.textlength(text, font=font) / 2, y), text, font=font, fill=fill)

def card(img, path, box, r=40):
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    f = Image.open(os.path.join(EST, path)).convert("RGB")
    k = max(bw / f.width, bh / f.height)
    f = f.resize((int(f.width * k) + 1, int(f.height * k) + 1), Image.LANCZOS)
    l, t = (f.width - bw) // 2, (f.height - bh) // 2
    f = f.crop((l, t, l + bw, t + bh))
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=r, fill=255)
    img.paste(f, (x0, y0), m)

# s1 adelanto del reel
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
center(d, 270, "Nuevo reel en el perfil", F(BOLD, 56), YEL)
center(d, 370, "¿Tu voz suena", F(SERIF, 86), WHITE)
center(d, 485, "a celular?", F(SERIF, 86), WHITE)
card(img, "micr-fono-condensador/a1.jpg", (160, 640, W - 160, 1240))
center(d, 1290, "Micrófono + trípode + filtro anti pop", F(BOLD, 44), WHITE)
center(d, 1370, clp(MIC["precio"]), F(BOLD, 64), YEL)
center(d, 1480, "Mándaselo al que quiere grabar", F(REG, 44), SOFT)
img.save(os.path.join(OUT, "s1.jpg"), quality=92)

# s2 ¿a quién le regalas cuál? (Navidad)
img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
center(d, 260, "Navidad en 2 semanas", F(BOLD, 52), STEEL)
center(d, 345, "¿Cuál le regalas", F(SERIF, 80), NAVY)
center(d, 450, "y a quién?", F(SERIF, 80), NAVY)
items = [("micr-fono-condensador/e4.jpg", "Micrófono", P("micrófono")),
         ("kit-teclado-y-rat-n-ga/e1.jpg", "Kit gamer LED", P("kit teclado")),
         ("m11-ventilador-inal-mb/a1.jpg", "Ventilador M11", P("ventilador")),
         ("irrigador-bucal-port-t/e1.jpg", "Irrigador bucal", P("irrigador"))]
cw, ch, gx, y0 = 340, 340, 80, 570
for i, (ph, name, p) in enumerate(items):
    x = (W - 2 * cw - gx) // 2 + (i % 2) * (cw + gx)
    y = y0 + (i // 2) * (ch + 150)
    d.rounded_rectangle([x - 6, y - 6, x + cw + 6, y + ch + 6], radius=44, fill=WHITE)
    card(img, ph, (x, y, x + cw, y + ch))
    center(d, y + ch + 18, name, F(BOLD, 44), NAVY, x + cw / 2)
    center(d, y + ch + 72, clp(p["precio"]), F(BOLD, 44), BLUE, x + cw / 2)
center(d, 1545, "Cuéntanos por DM", F(BOLD, 50), NAVY)
img.save(os.path.join(OUT, "s2.jpg"), quality=92)

# s3 pregunta frecuente: ¿es seguro?
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 280, "Pregunta frecuente", F(BOLD, 56), YEL)
center(d, 400, "¿Es seguro", F(SERIF, 100), WHITE)
center(d, 530, "comprarles?", F(SERIF, 100), WHITE)
d.rounded_rectangle([100, 720, W - 100, 1260], radius=40, fill=WHITE)
center(d, 780, "Sí", F(SERIF, 110), NAVY)
lines = [("Compras por Mercado Libre", BOLD, NAVY), ("y pagas con Mercado Pago:", BOLD, NAVY),
         ("tu pago queda protegido", BOLD, BLUE), ("Envío a todo Chile", REG, STEEL)]
y = 950
for t, fo, c in lines:
    center(d, y, t, F(fo, 48), c); y += 72
center(d, 1350, "Hasta 6 cuotas sin interés", F(REG, 50), SOFT)
center(d, 1450, "www.myausel.com", F(BOLD, 56), YEL)
img.save(os.path.join(OUT, "s3.jpg"), quality=92)
print("ok")

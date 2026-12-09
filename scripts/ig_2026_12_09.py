import os
from PIL import Image, ImageDraw, ImageFont

# Corrida 2026-12-09: historias (adelanto reel kit gamer, cuotas, cómo comprar).
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, "ig", "2026-12-09")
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
center(d, 370, "¿Vacaciones con", F(SERIF, 86), WHITE)
center(d, 485, "setup aburrido?", F(SERIF, 86), WHITE)
card(img, "e1.jpg", (160, 640, W - 160, 1240))
center(d, 1300, "Kit teclado + mouse gamer LED", F(BOLD, 46), WHITE)
center(d, 1380, "$16.990", F(BOLD, 64), YEL)
center(d, 1490, "Mándasela al gamer de tu casa", F(REG, 44), SOFT)
img.save(os.path.join(OUT, "s1.jpg"), quality=92)

# s2 pregunta frecuente: cuotas
img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
center(d, 270, "Pregunta frecuente", F(BOLD, 52), STEEL)
center(d, 360, "¿Puedo pagar", F(SERIF, 86), NAVY)
center(d, 475, "en cuotas?", F(SERIF, 86), NAVY)
d.rounded_rectangle([100, 640, W - 100, 1180], radius=40, fill=WHITE)
center(d, 700, "Sí, hasta", F(BOLD, 60), NAVY)
center(d, 790, "6 cuotas", F(SERIF, 120), BLUE)
center(d, 950, "sin interés", F(BOLD, 60), NAVY)
center(d, 1060, "Pagas con Mercado Pago", F(REG, 44), STEEL)
center(d, 1280, "Ej: kit gamer $16.990", F(BOLD, 52), NAVY)
center(d, 1360, "= 6 cuotas de $2.832", F(BOLD, 52), BLUE)
center(d, 1480, "www.myausel.com", F(BOLD, 48), BLUE)
img.save(os.path.join(OUT, "s2.jpg"), quality=92)

# s3 cómo comprar en 3 pasos
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 280, "¿Cómo compro?", F(SERIF, 90), WHITE)
center(d, 400, "En 3 pasos", F(BOLD, 60), YEL)
d.rounded_rectangle([100, 540, W - 100, 1240], radius=40, fill=WHITE)
pasos = [("Entra a www.myausel.com", "y elige tu producto"), ("Toca Comprar", "te lleva a Mercado Libre"), ("Paga con Mercado Pago", "hasta 6 cuotas sin interés")]
for i, (t, s) in enumerate(pasos):
    y = 590 + i * 220
    d.ellipse([150, y + 30, 260, y + 140], fill=YEL)
    n = str(i + 1); fo = F(BOLD, 64)
    d.text((205 - d.textlength(n, font=fo) / 2, y + 45), n, font=fo, fill=NAVY)
    d.text((300, y + 35), t, font=F(BOLD, 48), fill=NAVY); d.text((300, y + 98), s, font=F(REG, 40), fill=BLUE)
    if i < 2: d.line([150, y + 190, W - 150, y + 190], fill=SOFT, width=3)
center(d, 1330, "Envío a todo Chile", F(BOLD, 56), WHITE)
center(d, 1430, "¿Dudas? Escríbenos por DM", F(BOLD, 52), YEL)
img.save(os.path.join(OUT, "s3.jpg"), quality=92)
print("ok")

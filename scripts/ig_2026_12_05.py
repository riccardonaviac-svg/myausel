import json, os
from PIL import Image, ImageDraw, ImageFont

# Corrida 2026-12-05 (sábado, carrusel): "5 tips para sobrevivir a la micro en verano" -> ventilador M11
# + 3 historias (adelanto del post, producto del día kit gamer como regalo, pregunta frecuente envío).
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, "ig", "2026-12-05")
os.makedirs(OUT, exist_ok=True)
NAVY, BLUE, SKY, STEEL, YEL = (6, 21, 43), (0, 63, 130), (239, 251, 252), (52, 102, 160), (255, 230, 0)
WHITE, SOFT, LIGHT, GREEN = (255, 255, 255), (197, 211, 230), (143, 195, 255), (0, 140, 70)
F = lambda name, size: ImageFont.truetype(os.path.join(SITE, "fonts", name), size)
SERIF, BOLD, REG = "Merriweather.ttf", "Lato-Bold.ttf", "Lato-Regular.ttf"
W = 1080
logo_white = Image.open(os.path.join(SITE, "img/logo-dark.png")).convert("RGBA")
clp = lambda n: "$" + f"{n:,}".replace(",", ".")

def center(d, y, text, font, fill):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)

def paste_logo(img, width, y):
    l = logo_white.resize((width, int(logo_white.height * width / logo_white.width)), Image.LANCZOS)
    img.paste(l, ((W - width) // 2, y), l)

P = {p["nombre"]: p for p in json.load(open(os.path.join(SITE, "products.json"), encoding="utf-8"))}
prod = lambda parte: next(v for k, v in P.items() if parte.lower() in k.lower())

def estudio(path, bw, bh, r=40, zoom=1.0, cy=0.5):
    f = Image.open(os.path.join(SITE, path)).convert("RGB")
    k = max(bw / f.width, bh / f.height) * zoom
    f = f.resize((int(f.width * k) + 1, int(f.height * k) + 1), Image.LANCZOS)
    l, t = (f.width - bw) // 2, int((f.height - bh) * cy)
    f = f.crop((l, t, l + bw, t + bh))
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=r, fill=255)
    return f, m

VEN, KIT = prod("Ventilador"), prod("Teclado")
cuota = lambda p: clp(round(p["precio"] / 6))

# --- Post 1080x1350 ---
H = 1350
def slide(num, titulo, lineas, nombre):
    img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
    d.rounded_rectangle([90, 90, 340, 160], radius=35, fill=BLUE)
    t = f"Tip {num} de 5"; fb = F(BOLD, 40)
    d.text((215 - d.textlength(t, font=fb) / 2, 102), t, font=fb, fill=WHITE)
    fn = F(SERIF, 230); n = str(num)
    d.text((W - 110 - d.textlength(n, font=fn), 40), n, font=fn, fill=(214, 236, 242))
    y = 330
    for ln in titulo:
        center(d, y, ln, F(SERIF, 76), NAVY); y += 106
    y = max(y + 50, 660)
    d.rounded_rectangle([90, y, W - 90, y + 420], radius=40, fill=WHITE)
    d.rounded_rectangle([W / 2 - 60, y + 50, W / 2 + 60, y + 62], radius=6, fill=YEL)
    yy = y + 110
    for ln in lineas:
        center(d, yy, ln, F(REG, 48), NAVY); yy += 72
    d.rectangle([0, H - 110, W, H], fill=NAVY)
    center(d, H - 82, "Guárdalo para enero", F(BOLD, 44), WHITE)
    img.save(os.path.join(OUT, nombre), quality=92)

# 1 portada
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
paste_logo(img, 280, 100)
center(d, 300, "Verano en Chile", F(BOLD, 52), YEL)
center(d, 400, "Cómo sobrevivir", F(SERIF, 104), WHITE)
center(d, 530, "a la micro", F(SERIF, 104), WHITE)
center(d, 660, "con calor", F(SERIF, 104), WHITE)
center(d, 860, "5 tips que vas a agradecer", F(SERIF, 56), LIGHT)
center(d, 940, "cuando llegue enero", F(SERIF, 56), LIGHT)
d.rounded_rectangle([290, 1070, 790, 1160], radius=45, fill=YEL)
center(d, 1085, "Desliza  →", F(BOLD, 46), NAVY)
center(d, 1230, "El último cambia todo", F(REG, 38), SOFT)
img.save(os.path.join(OUT, "1.jpg"), quality=92)

slide(1, ["Sal con tu", "botella de agua"],
      ["Tómala de a poco durante", "el viaje, antes de tener sed.", "Con calor se nota la diferencia."], "2.jpg")
slide(2, ["Ropa clara", "y liviana"],
      ["Colores claros y telas como", "algodón o lino. Lo oscuro", "se calienta mucho más al sol."], "3.jpg")
slide(3, ["Fíjate de qué lado", "pega el sol"],
      ["Antes de sentarte, mira", "dónde da el sol y elige", "el lado de la sombra."], "4.jpg")
slide(4, ["Esquiva las horas", "más calurosas"],
      ["Si puedes, mueve tus trámites", "a la mañana o al final", "de la tarde."], "5.jpg")
slide(5, ["Lleva el aire", "contigo"],
      ["Un ventilador de mano en", "el bolso y el viaje se aguanta", "distinto. Mira el siguiente →"], "6.jpg")

# 7 cierre producto
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 90, "Para el calor en la micro", F(BOLD, 50), YEL)
center(d, 165, "Ventilador de mano M11", F(SERIF, 76), WHITE)
f, m = estudio("img/estudio/m11-ventilador-inal-mb/a1.jpg", 760, 560)
img.paste(f, ((W - 760) // 2, 280), m)
y = 865
for t in ["Inalámbrico, 120 niveles de velocidad", "Pantalla LED que muestra el nivel"]:
    center(d, y, t, F(BOLD, 44), SOFT); y += 62
center(d, 990, clp(VEN["precio"]), F(BOLD, 96), WHITE)
center(d, 1105, f"o 6 cuotas de {cuota(VEN)} sin interés", F(REG, 42), SOFT)
center(d, 1190, "Síguenos: @auselspa", F(BOLD, 50), YEL)
center(d, 1260, "www.myausel.com", F(BOLD, 42), WHITE)
img.save(os.path.join(OUT, "7.jpg"), quality=92)

# --- Historias 1080x1920 (texto entre y=250 y 1600) ---
H = 1920
# s1 adelanto
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
center(d, 290, "Nuevo post", F(BOLD, 60), YEL)
center(d, 420, "¿Te asas en", F(SERIF, 100), WHITE)
center(d, 550, "la micro?", F(SERIF, 100), WHITE)
d.rounded_rectangle([110, 760, W - 110, 1080], radius=40, fill=WHITE)
center(d, 810, "5 tips para sobrevivir", F(SERIF, 62), NAVY)
center(d, 900, "al calor del verano", F(SERIF, 62), NAVY)
center(d, 1000, "(el último es nuestro favorito)", F(REG, 44), STEEL)
center(d, 1160, "Guárdalo y compártelo con", F(REG, 54), SOFT)
center(d, 1235, "quien viaja todos los días", F(REG, 54), SOFT)
d.rounded_rectangle([240, 1360, 840, 1470], radius=55, fill=YEL)
center(d, 1382, "Míralo en el perfil", F(BOLD, 52), NAVY)
center(d, 1520, "@auselspa", F(BOLD, 52), SOFT)
img.save(os.path.join(OUT, "s1.jpg"), quality=92)

# s2 producto del día: kit gamer (regalo de Navidad)
img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
center(d, 270, "Idea de regalo", F(BOLD, 56), BLUE)
center(d, 360, "Kit teclado + mouse gamer", F(SERIF, 68), NAVY)
f, m = estudio("img/estudio/kit-teclado-y-rat-n-ga/e4.jpg", 800, 640, zoom=1.25, cy=0.68)
img.paste(f, ((W - 800) // 2, 500), m)
y = 1180
for t in ["Teclado y mouse en un solo kit", "Con luces LED"]:
    center(d, y, t, F(BOLD, 48), STEEL); y += 68
center(d, 1330, clp(KIT["precio"]), F(BOLD, 100), BLUE)
center(d, 1460, f"6 cuotas de {cuota(KIT)} sin interés", F(REG, 46), GREEN)
center(d, 1530, "www.myausel.com", F(BOLD, 52), NAVY)
img.save(os.path.join(OUT, "s2.jpg"), quality=92)

# s3 pregunta frecuente: envío
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 280, "Nos preguntan harto", F(BOLD, 56), YEL)
center(d, 400, "¿Llega a", F(SERIF, 104), WHITE)
center(d, 530, "regiones?", F(SERIF, 104), WHITE)
d.rounded_rectangle([110, 740, W - 110, 1180], radius=40, fill=WHITE)
fs = F(SERIF, 120); tw = d.textlength("Sí", font=fs)
center(d, 780, "Sí", fs, GREEN)
center(d, 950, "Enviamos a todo Chile.", F(BOLD, 52), NAVY)
center(d, 1030, "Compras por Mercado Libre", F(REG, 46), NAVY)
center(d, 1095, "y tu pago queda protegido.", F(REG, 46), NAVY)
center(d, 1280, "Hasta 6 cuotas sin interés", F(BOLD, 54), WHITE)
center(d, 1400, "www.myausel.com", F(BOLD, 56), YEL)
center(d, 1500, "¿Otra duda? Escríbenos por DM", F(REG, 48), SOFT)
img.save(os.path.join(OUT, "s3.jpg"), quality=92)
print("ok", sorted(os.listdir(OUT)))

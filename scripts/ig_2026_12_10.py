import json, os
from PIL import Image, ImageDraw, ImageFont

# Corrida 2026-12-10 (jueves, carrusel): "Mitos y verdades" de 5 frases que escuchamos harto,
# una por producto + compra online. Pensado para guardar/compartir.
# Historias: adelanto tipo quiz, producto del día (ventilador M11), pregunta frecuente (regiones).
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, "ig", "2026-12-10")
os.makedirs(OUT, exist_ok=True)
NAVY, BLUE, SKY, STEEL, YEL = (6, 21, 43), (0, 63, 130), (239, 251, 252), (52, 102, 160), (255, 230, 0)
WHITE, SOFT, LIGHT, GREEN, RED = (255, 255, 255), (197, 211, 230), (143, 195, 255), (0, 140, 70), (200, 40, 50)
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

MIC, KIT, VEN, IRR = prod("Micrófono"), prod("Teclado"), prod("Ventilador"), prod("Irrigador")
cuota = lambda p: clp(round(p["precio"] / 6))

def badge(d, y, texto, color):
    fb = F(BOLD, 54); tw = d.textlength(texto, font=fb)
    d.rounded_rectangle([(W - tw) / 2 - 50, y, (W + tw) / 2 + 50, y + 90], radius=45, fill=color)
    center(d, y + 14, texto, fb, WHITE)

# --- Post 1080x1350 ---
H = 1350
def slide(num, frase, veredicto, color, expl, foto, pie, archivo, zoom=1.0, cy=0.5):
    img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
    fb = F(BOLD, 36)
    d.text((90, 70), f"{num}/5", font=fb, fill=STEEL)
    t = "¿Mito o verdad?"
    d.text((W - 90 - d.textlength(t, font=fb), 70), t, font=fb, fill=STEEL)
    y = 150
    for ln in frase:
        center(d, y, ln, F(SERIF, 62), NAVY); y += 86
    y += 20
    badge(d, y, veredicto, color); y += 125
    for ln in expl:
        center(d, y, ln, F(REG, 40), STEEL); y += 54
    y += 25
    bh = 1130 - y
    if foto:
        f, m = estudio(foto, 700, bh, zoom=zoom, cy=cy)
        img.paste(f, ((W - 700) // 2, y), m)
    else:
        d.rounded_rectangle([190, y, W - 190, y + bh], radius=40, fill=WHITE)
        items = ["Pago protegido", "Envío a todo Chile", "Hasta 6 cuotas", "Compra en 3 pasos"]
        gap = bh / len(items)
        for i, t in enumerate(items):
            yy = y + gap * i + gap / 2 - 32
            d.ellipse([250, yy, 314, yy + 64], fill=GREEN)
            d.line([(266, yy + 34), (279, yy + 47), (300, yy + 20)], fill=WHITE, width=8)
            d.text((345, yy + 4), t, font=F(BOLD, 48), fill=NAVY)
    d.rectangle([0, H - 190, W, H], fill=NAVY)
    center(d, H - 165, pie[0], F(BOLD, 44), YEL)
    center(d, H - 95, pie[1], F(REG, 40), WHITE)
    img.save(os.path.join(OUT, archivo), quality=92)

# 1 portada
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
paste_logo(img, 280, 100)
center(d, 300, "¿Cuántos creías?", F(BOLD, 52), YEL)
center(d, 430, "Mitos y", F(SERIF, 124), WHITE)
center(d, 580, "verdades", F(SERIF, 124), WHITE)
center(d, 800, "5 frases que escuchamos harto", F(SERIF, 50), LIGHT)
center(d, 875, "(spoiler: la 5 no es tan simple)", F(SERIF, 50), LIGHT)
d.rounded_rectangle([290, 1020, 790, 1110], radius=45, fill=YEL)
center(d, 1035, "Desliza  →", F(BOLD, 46), NAVY)
center(d, 1200, "Guárdalo y compártelo", F(REG, 40), SOFT)
img.save(os.path.join(OUT, "1.jpg"), quality=92)

slide(1, ["\"El irrigador reemplaza", "al cepillo\""], "MITO", RED,
      ["No lo reemplaza, lo complementa: el chorro", "de agua ayuda entre dientes y frenillos."],
      "img/estudio/irrigador-bucal-port-t/e1.jpg",
      ["Irrigador bucal inalámbrico", f"{clp(IRR['precio'])}  ·  6 cuotas de {cuota(IRR)} sin interés"], "2.jpg")
slide(2, ["\"Para grabar bien", "necesitas un estudio\""], "MITO", RED,
      ["Con micrófono condensador, trípode y", "filtro anti pop ya grabas desde tu pieza."],
      "img/estudio/micr-fono-condensador/a1.jpg",
      ["Micrófono condensador", f"{clp(MIC['precio'])}  ·  6 cuotas de {cuota(MIC)} sin interés"], "3.jpg")
slide(3, ["\"Un ventilador de mano", "no refresca nada\""], "MITO", RED,
      ["El M11 tiene motor turbina y 120 niveles:", "de brisa suave a modo turbo."],
      "img/estudio/m11-ventilador-inal-mb/a1.jpg",
      ["Ventilador de mano M11", f"{clp(VEN['precio'])}  ·  6 cuotas de {cuota(VEN)} sin interés"], "4.jpg")
slide(4, ["\"Un setup gamer", "tiene que ser caro\""], "MITO", RED,
      ["Un kit de teclado + mouse con luces LED", f"cuesta {clp(KIT['precio'])}, en 6 cuotas sin interés."],
      "img/estudio/kit-teclado-y-rat-n-ga/e4.jpg",
      ["Kit teclado + mouse gamer", f"{clp(KIT['precio'])}  ·  6 cuotas de {cuota(KIT)} sin interés"], "5.jpg", zoom=1.3, cy=0.66)
slide(5, ["\"Comprar online", "es arriesgado\""], "DEPENDE", STEEL,
      ["Nosotros vendemos por Mercado Libre:", "tu pago queda protegido con Mercado Pago."],
      None,
      ["Todo en www.myausel.com", "Cada producto te lleva a Mercado Libre"], "6.jpg")

# 7 cierre
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 140, "¿Cuántos creías?", F(SERIF, 80), WHITE)
d.rounded_rectangle([110, 300, W - 110, 720], radius=40, fill=WHITE)
center(d, 350, "Comparte este post", F(SERIF, 60), NAVY)
center(d, 440, "con quien todavía", F(SERIF, 60), NAVY)
center(d, 530, "cree alguno", F(SERIF, 60), NAVY)
d.rounded_rectangle([W / 2 - 60, 640, W / 2 + 60, 652], radius=6, fill=YEL)
for i, t in enumerate(["Envío a todo Chile", "Hasta 6 cuotas sin interés", "Pago protegido con Mercado Pago"]):
    center(d, 800 + i * 66, t, F(REG, 46), SOFT)
center(d, 1060, "Síguenos: @auselspa", F(BOLD, 56), YEL)
center(d, 1150, "www.myausel.com", F(BOLD, 48), WHITE)
img.save(os.path.join(OUT, "7.jpg"), quality=92)

# --- Historias 1080x1920 (texto entre y=250 y 1600) ---
H = 1920
# s1 adelanto tipo quiz
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
center(d, 290, "Nuevo post", F(BOLD, 60), YEL)
center(d, 420, "¿Mito o", F(SERIF, 110), WHITE)
center(d, 560, "verdad?", F(SERIF, 110), WHITE)
d.rounded_rectangle([110, 780, W - 110, 1100], radius=40, fill=WHITE)
center(d, 840, "\"El irrigador", F(SERIF, 66), NAVY)
center(d, 935, "reemplaza al cepillo\"", F(SERIF, 66), NAVY)
center(d, 1180, "Piénsalo bien...", F(REG, 54), SOFT)
d.rounded_rectangle([170, 1300, 910, 1410], radius=55, fill=YEL)
center(d, 1322, "Respuesta en el perfil", F(BOLD, 52), NAVY)
center(d, 1470, "@auselspa", F(BOLD, 52), SOFT)
img.save(os.path.join(OUT, "s1.jpg"), quality=92)

# s2 producto del día: ventilador M11
img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
center(d, 270, "Producto del día", F(BOLD, 56), BLUE)
center(d, 360, "Ventilador de mano M11", F(SERIF, 66), NAVY)
f, m = estudio("img/estudio/m11-ventilador-inal-mb/a2.jpg", 800, 640)
img.paste(f, ((W - 800) // 2, 500), m)
y = 1180
for t in ["Inalámbrico, cabe en la cartera", "120 niveles de velocidad"]:
    center(d, y, t, F(BOLD, 48), STEEL); y += 68
center(d, 1330, clp(VEN["precio"]), F(BOLD, 100), BLUE)
center(d, 1460, f"6 cuotas de {cuota(VEN)} sin interés", F(REG, 46), GREEN)
center(d, 1530, "www.myausel.com", F(BOLD, 52), NAVY)
img.save(os.path.join(OUT, "s2.jpg"), quality=92)

# s3 pregunta frecuente: regiones
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 280, "Pregunta frecuente", F(BOLD, 56), YEL)
center(d, 400, "¿Envían a", F(SERIF, 104), WHITE)
center(d, 530, "regiones?", F(SERIF, 104), WHITE)
d.rounded_rectangle([110, 730, W - 110, 1150], radius=40, fill=WHITE)
center(d, 790, "¡Sí!", F(SERIF, 96), NAVY)
center(d, 930, "Enviamos a todo Chile", F(BOLD, 56), NAVY)
center(d, 1010, "por Mercado Libre", F(BOLD, 56), NAVY)
center(d, 1240, "Hasta 6 cuotas sin interés", F(REG, 50), SOFT)
center(d, 1310, "Pago protegido con Mercado Pago", F(REG, 50), SOFT)
center(d, 1440, "¿Dudas? Escríbenos por DM", F(BOLD, 50), YEL)
center(d, 1515, "www.myausel.com", F(BOLD, 50), WHITE)
img.save(os.path.join(OUT, "s3.jpg"), quality=92)
print("ok", sorted(os.listdir(OUT)))

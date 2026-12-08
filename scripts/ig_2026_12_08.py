import json, os
from PIL import Image, ImageDraw, ImageFont

# Corrida 2026-12-08 (martes, carrusel): "¿Cuál de estos eres tú?" 4 tipos de persona -> 4 productos,
# pensado para etiquetar amigos. Historias: adelanto del post, producto del día (micrófono), cómo comprar.
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, "ig", "2026-12-08")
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

MIC, KIT, VEN, IRR = prod("Micrófono"), prod("Teclado"), prod("Ventilador"), prod("Irrigador")
cuota = lambda p: clp(round(p["precio"] / 6))

# --- Post 1080x1350 ---
H = 1350
def tipo(num, titulo, rasgo, foto, nombre_prod, p, archivo, zoom=1.0, cy=0.5):
    img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
    d.ellipse([90, 70, 210, 190], fill=BLUE)
    n = str(num); fn = F(SERIF, 74)
    d.text((150 - d.textlength(n, font=fn) / 2, 82), n, font=fn, fill=WHITE)
    fb = F(BOLD, 40); t = "¿Eres tú?"
    d.text((W - 90 - d.textlength(t, font=fb), 110), t, font=fb, fill=STEEL)
    y = 230
    for ln in titulo:
        center(d, y, ln, F(SERIF, 70), NAVY); y += 96
    y += 10
    for ln in rasgo:
        center(d, y, ln, F(REG, 42), STEEL); y += 58
    y += 30
    bh = 1110 - y
    f, m = estudio(foto, 760, bh, zoom=zoom, cy=cy)
    img.paste(f, ((W - 760) // 2, y), m)
    d.rectangle([0, H - 220, W, H], fill=NAVY)
    center(d, H - 200, f"Necesitas: {nombre_prod}", F(BOLD, 44), YEL)
    center(d, H - 130, f"{clp(p['precio'])}  ·  6 cuotas de {cuota(p)} sin interés", F(REG, 40), WHITE)
    center(d, H - 70, "Etiqueta a tu amigo que es así", F(REG, 34), SOFT)
    img.save(os.path.join(OUT, archivo), quality=92)

# 1 portada
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
paste_logo(img, 280, 100)
center(d, 300, "Test rápido", F(BOLD, 52), YEL)
center(d, 420, "¿Cuál de", F(SERIF, 112), WHITE)
center(d, 560, "estos eres", F(SERIF, 112), WHITE)
center(d, 700, "tú?", F(SERIF, 112), WHITE)
center(d, 890, "4 tipos de personas que todos", F(SERIF, 52), LIGHT)
center(d, 965, "conocemos (y etiquetamos)", F(SERIF, 52), LIGHT)
d.rounded_rectangle([290, 1080, 790, 1170], radius=45, fill=YEL)
center(d, 1095, "Desliza  →", F(BOLD, 46), NAVY)
center(d, 1235, "Seguro te reconoces en uno", F(REG, 38), SOFT)
img.save(os.path.join(OUT, "1.jpg"), quality=92)

tipo(1, ["El que sueña con", "tener su podcast"], ["Tiene la idea, el nombre y el logo.", "Le falta el micrófono."],
     "img/estudio/micr-fono-condensador/a1.jpg", "micrófono condensador", MIC, "2.jpg")
tipo(2, ["El que vive pegado", "al computador"], ["\"Una partida más y me acuesto.\"", "Son las 3 de la mañana."],
     "img/estudio/kit-teclado-y-rat-n-ga/e4.jpg", "kit teclado + mouse gamer", KIT, "3.jpg", zoom=1.3, cy=0.66)
tipo(3, ["El que siempre", "tiene calor"], ["Con 18 grados ya dice", "\"qué calor hace\"."],
     "img/estudio/m11-ventilador-inal-mb/a1.jpg", "ventilador de mano M11", VEN, "4.jpg")
tipo(4, ["El obsesionado", "con su sonrisa"], ["Hilo dental, enjuague y cepillo.", "Siempre quiere algo más."],
     "img/estudio/irrigador-bucal-port-t/e1.jpg", "irrigador bucal", IRR, "5.jpg")

# 6 cierre
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 140, "¿Ya sabes cuál eres?", F(SERIF, 76), WHITE)
d.rounded_rectangle([110, 300, W - 110, 760], radius=40, fill=WHITE)
center(d, 350, "Etiqueta a tus amigos", F(SERIF, 60), NAVY)
center(d, 440, "en su número", F(SERIF, 60), NAVY)
d.rounded_rectangle([W / 2 - 60, 550, W / 2 + 60, 562], radius=6, fill=YEL)
center(d, 600, "1 podcast · 2 gamer", F(BOLD, 46), STEEL)
center(d, 665, "3 caluroso · 4 sonrisa", F(BOLD, 46), STEEL)
for i, t in enumerate(["Envío a todo Chile", "Hasta 6 cuotas sin interés", "Pago protegido con Mercado Pago"]):
    center(d, 830 + i * 66, t, F(REG, 46), SOFT)
center(d, 1090, "Síguenos: @auselspa", F(BOLD, 56), YEL)
center(d, 1180, "www.myausel.com", F(BOLD, 48), WHITE)
img.save(os.path.join(OUT, "6.jpg"), quality=92)

# --- Historias 1080x1920 (texto entre y=250 y 1600) ---
H = 1920
# s1 adelanto
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
center(d, 290, "Nuevo post", F(BOLD, 60), YEL)
center(d, 420, "¿Cuál de", F(SERIF, 104), WHITE)
center(d, 555, "estos eres tú?", F(SERIF, 104), WHITE)
d.rounded_rectangle([110, 760, W - 110, 1120], radius=40, fill=WHITE)
for i, t in enumerate(["1. El del podcast", "2. El gamer", "3. El caluroso", "4. El de la sonrisa"]):
    center(d, 795 + i * 78, t, F(BOLD, 54), NAVY)
center(d, 1190, "Etiqueta a tus amigos", F(REG, 54), SOFT)
center(d, 1265, "en su número", F(REG, 54), SOFT)
d.rounded_rectangle([240, 1370, 840, 1480], radius=55, fill=YEL)
center(d, 1392, "Míralo en el perfil", F(BOLD, 52), NAVY)
center(d, 1525, "@auselspa", F(BOLD, 52), SOFT)
img.save(os.path.join(OUT, "s1.jpg"), quality=92)

# s2 producto del día: micrófono
img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
center(d, 270, "Producto del día", F(BOLD, 56), BLUE)
center(d, 360, "Micrófono condensador", F(SERIF, 70), NAVY)
f, m = estudio("img/estudio/micr-fono-condensador/a1.jpg", 800, 640)
img.paste(f, ((W - 800) // 2, 500), m)
y = 1180
for t in ["Con trípode y filtro anti pop", "Para podcast, clases o canciones"]:
    center(d, y, t, F(BOLD, 48), STEEL); y += 68
center(d, 1330, clp(MIC["precio"]), F(BOLD, 100), BLUE)
center(d, 1460, f"6 cuotas de {cuota(MIC)} sin interés", F(REG, 46), GREEN)
center(d, 1530, "www.myausel.com", F(BOLD, 52), NAVY)
img.save(os.path.join(OUT, "s2.jpg"), quality=92)

# s3 cómo comprar
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 280, "Nos preguntan harto", F(BOLD, 56), YEL)
center(d, 400, "¿Cómo", F(SERIF, 104), WHITE)
center(d, 530, "compro?", F(SERIF, 104), WHITE)
d.rounded_rectangle([110, 730, W - 110, 1250], radius=40, fill=WHITE)
pasos = [("1", "Entra a www.myausel.com"), ("2", "Elige y toca Comprar"), ("3", "Paga en Mercado Libre")]
for i, (n, t) in enumerate(pasos):
    yy = 790 + i * 150
    d.ellipse([170, yy, 270, yy + 100], fill=YEL)
    fn = F(BOLD, 60); d.text((220 - d.textlength(n, font=fn) / 2, yy + 14), n, font=fn, fill=NAVY)
    d.text((300, yy + 22), t, font=F(BOLD, 50), fill=NAVY)
center(d, 1320, "Envío a todo Chile", F(BOLD, 54), WHITE)
center(d, 1395, "Hasta 6 cuotas sin interés", F(REG, 50), SOFT)
center(d, 1500, "¿Dudas? Escríbenos por DM", F(BOLD, 50), YEL)
img.save(os.path.join(OUT, "s3.jpg"), quality=92)
print("ok", sorted(os.listdir(OUT)))

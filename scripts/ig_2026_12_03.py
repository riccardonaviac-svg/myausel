import io, json, os, urllib.request
from PIL import Image, ImageDraw, ImageFont

# Corrida 2026-12-03 (jueves, carrusel): "Mitos y verdades del cuidado dental" -> irrigador bucal
# + 3 historias (adelanto "¿mito o verdad?", producto del día micrófono, cómo comprar en 3 pasos).
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, "ig", "2026-12-03")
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

def estudio(path, bw, bh, r=40, zoom=1.0):
    f = Image.open(os.path.join(SITE, path)).convert("RGB")
    k = max(bw / f.width, bh / f.height) * zoom
    f = f.resize((int(f.width * k) + 1, int(f.height * k) + 1), Image.LANCZOS)
    l, t = (f.width - bw) // 2, (f.height - bh) // 2
    f = f.crop((l, t, l + bw, t + bh))
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=r, fill=255)
    return f, m

IRR, MIC = prod("Irrigador"), prod("Micrófono")
cuota = lambda p: clp(round(p["precio"] / 6))

# --- Post 1080x1350 ---
H = 1350
def slide(num, frase, veredicto, lineas, nombre):
    es_mito = veredicto == "MITO"
    img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
    d.rounded_rectangle([90, 90, 340, 160], radius=35, fill=BLUE)
    t = f"{num} de 5"; fb = F(BOLD, 40)
    d.text((215 - d.textlength(t, font=fb) / 2, 102), t, font=fb, fill=WHITE)
    center(d, 220, "Se dice que...", F(REG, 46), STEEL)
    y = 300
    for ln in frase:
        center(d, y, ln, F(SERIF, 70), NAVY); y += 98
    y = max(y + 40, 640)
    d.rounded_rectangle([90, y, W - 90, y + 540], radius=40, fill=WHITE)
    col = RED if es_mito else GREEN
    fv = F(BOLD, 64); tw = d.textlength(veredicto, font=fv)
    d.rounded_rectangle([(W - tw) / 2 - 50, y + 40, (W + tw) / 2 + 50, y + 140], radius=50, fill=col)
    center(d, y + 52, veredicto, fv, WHITE)
    yy = y + 190
    for ln in lineas:
        center(d, yy, ln, F(REG, 46), NAVY); yy += 70
    d.rectangle([0, H - 110, W, H], fill=NAVY)
    center(d, H - 82, "www.myausel.com", F(BOLD, 44), WHITE)
    img.save(os.path.join(OUT, nombre), quality=92)

# 1 portada
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
paste_logo(img, 280, 100)
center(d, 300, "Cuidado dental", F(BOLD, 52), YEL)
center(d, 410, "Mitos y", F(SERIF, 120), WHITE)
center(d, 550, "verdades", F(SERIF, 120), WHITE)
center(d, 760, "¿Cuántos de estos", F(SERIF, 66), LIGHT)
center(d, 850, "te creías?", F(SERIF, 66), LIGHT)
d.rounded_rectangle([290, 1000, 790, 1090], radius=45, fill=YEL)
center(d, 1015, "Desliza  →", F(BOLD, 46), NAVY)
center(d, 1190, "El primero le pasa a casi todos", F(REG, 38), SOFT)
img.save(os.path.join(OUT, "1.jpg"), quality=92)

slide(1, ["“Si me cepillo bien,", "no necesito", "nada más”"], "MITO",
      ["El cepillo limpia las caras", "del diente, pero entre medio", "cuesta llegar. Por eso se", "recomienda limpiar entre dientes."], "2.jpg")
slide(2, ["“El irrigador", "reemplaza", "al cepillo”"], "MITO",
      ["No lo reemplaza, lo complementa.", "Se usa junto al cepillo,", "no en vez de él."], "3.jpg")
slide(3, ["“El irrigador es solo", "para gente", "con brackets”"], "MITO",
      ["Lo puede usar cualquiera.", "Eso sí, con brackets se agradece", "harto porque el agua pasa", "por donde el cepillo no entra."], "4.jpg")
slide(4, ["“Para usarlo", "necesitas un enchufe", "en el baño”"], "MITO",
      ["Hay irrigadores inalámbricos", "y portátiles: los cargas,", "los llevas en el bolso y los", "usas donde quieras."], "5.jpg")
slide(5, ["“Ir al dentista", "sigue siendo", "clave”"], "VERDAD",
      ["Nada reemplaza tu control.", "Pregúntale qué limpieza", "entre dientes te conviene", "más a ti."], "6.jpg")

# 7 cierre producto
img = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(img)
center(d, 90, "Para limpiar entre dientes", F(BOLD, 50), YEL)
center(d, 165, "Irrigador bucal", F(SERIF, 88), WHITE)
f, m = estudio("img/estudio/irrigador-bucal-port-t/e1.jpg", 760, 560)
img.paste(f, ((W - 760) // 2, 280), m)
y = 865
for t in ["Inalámbrico y portátil", "Trae 4 boquillas"]:
    center(d, y, t, F(BOLD, 46), SOFT); y += 62
center(d, 990, clp(IRR["precio"]), F(BOLD, 96), WHITE)
center(d, 1105, f"o 6 cuotas de {cuota(IRR)} sin interés", F(REG, 42), SOFT)
center(d, 1190, "Síguenos: @auselspa", F(BOLD, 50), YEL)
center(d, 1260, "www.myausel.com", F(BOLD, 42), WHITE)
img.save(os.path.join(OUT, "7.jpg"), quality=92)

# --- Historias 1080x1920 (texto entre y=250 y 1600) ---
H = 1920
# s1 adelanto
img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
center(d, 290, "Nuevo post", F(BOLD, 60), YEL)
center(d, 420, "¿Mito o verdad?", F(SERIF, 96), WHITE)
d.rounded_rectangle([110, 620, W - 110, 980], radius=40, fill=WHITE)
y = 670
for ln in ["“Si me cepillo bien,", "no necesito", "nada más”"]:
    center(d, y, ln, F(SERIF, 72), NAVY); y += 100
center(d, 1060, "Piénsalo y mira la", F(REG, 56), SOFT)
center(d, 1135, "respuesta en el post de hoy", F(REG, 56), SOFT)
d.rounded_rectangle([240, 1300, 840, 1410], radius=55, fill=YEL)
center(d, 1322, "Míralo en el perfil", F(BOLD, 52), NAVY)
center(d, 1480, "@auselspa", F(BOLD, 52), SOFT)
img.save(os.path.join(OUT, "s1.jpg"), quality=92)

# s2 producto del día: micrófono
img = Image.new("RGB", (W, H), SKY); d = ImageDraw.Draw(img)
center(d, 270, "Producto del día", F(BOLD, 56), BLUE)
center(d, 360, "Micrófono condensador", F(SERIF, 76), NAVY)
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
center(d, 280, "¿Cómo compro?", F(SERIF, 96), WHITE)
center(d, 420, "En 3 pasos", F(BOLD, 60), YEL)
pasos = [("Entra a", "www.myausel.com"), ("Elige tu producto", "y toca Comprar"), ("Pagas en Mercado Libre", "con Mercado Pago")]
y = 580
for n, (a, b) in enumerate(pasos, 1):
    d.ellipse([110, y, 210, y + 100], fill=YEL)
    fn = F(BOLD, 60); d.text((160 - d.textlength(str(n), font=fn) / 2, y + 14), str(n), font=fn, fill=NAVY)
    d.text((250, y), a, font=F(BOLD, 52), fill=WHITE)
    d.text((250, y + 66), b, font=F(REG, 48), fill=SOFT)
    y += 210
d.rounded_rectangle([110, 1230, W - 110, 1430], radius=36, fill=WHITE)
center(d, 1260, "Envío a todo Chile", F(BOLD, 50), NAVY)
center(d, 1340, "Hasta 6 cuotas sin interés", F(BOLD, 50), GREEN)
center(d, 1500, "¿Dudas? Escríbenos por DM", F(BOLD, 52), YEL)
img.save(os.path.join(OUT, "s3.jpg"), quality=92)
print("ok", sorted(os.listdir(OUT)))

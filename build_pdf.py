# -*- coding: utf-8 -*-
"""Genera el deck de 5 slides en PDF (sin LibreOffice) con reportlab."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

W, H = 960, 540
BG=HexColor('#0a0a0b'); INK=HexColor('#ECEAE5'); MUT=HexColor('#8b8a85'); GOLD=HexColor('#C9A45C'); CARD=HexColor('#16181f')
MX = 70
OUT = "/Users/diegohumbertocruzlinares/Documents/Armetis Legal/Hackaton/ARMETIS - Pitch Hackathon.pdf"
c = canvas.Canvas(OUT, pagesize=(W, H))

def wrap(s, font, size, maxw):
    out=[]; cur=''
    for w in s.split():
        t=(cur+' '+w).strip()
        if c.stringWidth(t, font, size) <= maxw: cur=t
        else: out.append(cur); cur=w
    if cur: out.append(cur)
    return out

def draw(x, ytop, font, size, color, s, maxw=None, leading=None):
    maxw = maxw or (W-2*MX); leading = leading or size*1.22
    c.setFont(font, size); c.setFillColor(color); y=ytop
    for ln in wrap(s, font, size, maxw):
        c.drawString(x, y, ln); y -= leading
    return y

def page(bg=BG):
    c.setFillColor(bg); c.rect(0,0,W,H, fill=1, stroke=0)

def kicker(s):
    c.setFont('Helvetica-Bold', 11); c.setFillColor(GOLD); c.drawString(MX, H-58, s.upper())

def bullets(items, ytop, size=15, gap=10):
    y=ytop
    for it in items:
        c.setFillColor(GOLD); c.setFont('Helvetica', size); c.drawString(MX, y, '—')
        y = draw(MX+24, y, 'Helvetica', size, INK, it, maxw=W-2*MX-24, leading=size*1.25) - gap
    return y

# ---- SLIDE 1 ----
page(); kicker('* Hackathon Legal · Lawgic')
c.setFont('Helvetica-Bold', 78); c.setFillColor(INK); c.drawString(MX, H-230, 'ARMETIS')
draw(MX, H-265, 'Helvetica', 24, MUT, 'Rating & Valuación de Catálogo Musical')
draw(MX, H-330, 'Helvetica-Oblique', 19, GOLD, '"El catálogo no es una playlist. Es un activo — y lo calificamos."')
c.showPage()

# ---- SLIDE 2 ----
page(); kicker('El problema')
draw(MX, H-130, 'Helvetica-Bold', 38, INK, 'El valor de un catálogo es invisible.')
bullets([
 'Los catálogos musicales son activos que se compran y venden (Queen $1.27 B; Hipgnosis > $4 B).',
 'Pero su valor es opaco — y depende de una higiene jurídica que nadie mide.',
 'El artista no sabe cuánto vale su catálogo, cuánto pierde en regalías, ni qué riesgos legales corre.',
], H-220, size=16, gap=16)
c.showPage()

# ---- SLIDE 3 ----
page(); kicker('La solución')
draw(MX, H-130, 'Helvetica-Bold', 36, INK, 'Diagnóstico legal + valuación + plan.')
draw(MX, H-180, 'Helvetica-Oblique', 17, GOLD, 'Spotify dice cuánto suena; el derecho, cuánto es tuyo y vendible.')
bullets([
 'Buscas al artista en Spotify (en vivo) -> catálogo canción por canción.',
 'Cargas Spotify for Artists + estado de distribuidora + label copy -> datos reales.',
 'Salida: valor de mercado + mapa de riesgos + semáforo de clearance + plan de acción.',
 'Dos vistas: catálogo (portafolio) y canción (due diligence).',
], H-235, size=15.5, gap=12)
c.showPage()

# ---- SLIDE 4 ----
page(); kicker('El criterio de valuación')
draw(MX, H-130, 'Helvetica-Bold', 31, INK, 'Calibrado con datos reales. Método de mercado.')
bullets([
 'Valor = regalía neta anual x múltiplo (nuevo 3-6x, establecido 8-14x, legendario 18-30x).',
 'Tarifa real calibrada con 2 artistas y 2 distribuidoras: ~$0.0013 USD por stream.',
 'El riesgo legal = dinero real no cobrado + descuento que aplica un comprador.',
], H-205, size=15.5, gap=11)
def cardbox(x, name, a, b):
    c.setFillColor(CARD); c.roundRect(x, 40, 390, 110, 12, fill=1, stroke=0)
    draw(x+22, 122, 'Helvetica-Bold', 15, GOLD, name)
    draw(x+22, 98, 'Helvetica', 14, MUT, a)
    draw(x+22, 72, 'Helvetica-Bold', 20, INK, b)
cardbox(MX, 'IKONIKO · 10.2M streams', 'Regalía real $17,615 USD/año', '-> $1.6M - $2.6M MXN')
cardbox(MX+420, 'MONDARKO · 1.3M streams', 'Regalía real $276 USD/año', '-> $15k - $26k MXN')
c.showPage()

# ---- SLIDE 5 ----
page(); kicker('El valor')
draw(MX, H-130, 'Helvetica-Bold', 30, INK, 'El motor de diagnóstico de un despacho de PI musical.')
bullets([
 'Artista: claridad de cuánto vale su catálogo y un plan para crecerlo.',
 'Despacho (Armetis): la 1a reunión se vuelve una lista de servicios justificada — registros INDAUTOR, máster, reserva, marca, SACM.',
 'Inversionista / sello: due diligence antes de comprar o dar un adelanto.',
], H-215, size=16, gap=14)
draw(MX, 120, 'Helvetica-Oblique', 17, GOLD,
     'Mercado opaco -> transparencia + rigor legal. Único en México que une finanzas y derecho de PI musical.')
c.showPage()

c.save()
print('OK ->', OUT)

# -*- coding: utf-8 -*-
"""Genera el deck de 5 slides para el Hackathon (estética Concrete Couture)."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

BG   = RGBColor(0x0A, 0x0A, 0x0B)
INK  = RGBColor(0xEC, 0xEA, 0xE5)
MUT  = RGBColor(0x9A, 0x99, 0x93)
GOLD = RGBColor(0xC9, 0xA4, 0x5C)
GREEN= RGBColor(0x7C, 0xC4, 0x91)
FONT = "Helvetica Neue"

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

def slide(fill=BG):
    s = prs.slides.add_slide(BLANK)
    bg = s.background           # fondo REAL del slide (sin trucos de capas)
    bg.fill.solid()
    bg.fill.fore_color.rgb = fill
    return s

def txt(s, x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space=6):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for i,(text,size,color,bold,italic) in enumerate(runs):
        p = tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(space); p.space_before = Pt(0)
        r = p.add_run(); r.text = text
        f = r.font; f.size = Pt(size); f.color.rgb = color; f.bold = bold; f.italic = italic; f.name = FONT
    return tb

def kicker(s, text):
    txt(s, 0.92, 0.7, 11, 0.5, [(text, 13, GOLD, True, False)])

def bullets(s, x, y, w, items, size=16, gap=10):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(4.5))
    tf = tb.text_frame; tf.word_wrap = True
    for i,it in enumerate(items):
        p = tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        r = p.add_run(); r.text = "—  " + it
        r.font.size = Pt(size); r.font.color.rgb = INK; r.font.name = FONT

# ---------- SLIDE 1 · PORTADA ----------
s = slide()
kicker(s, "✶  HACKATHON LEGAL · LAWGIC")
txt(s, 0.9, 2.2, 11.5, 2.2, [
    ("ARMETIS", 76, INK, True, False),
    ("Rating & Valuación de Catálogo Musical", 28, MUT, False, False),
])
txt(s, 0.92, 5.0, 11, 1.4, [
    ("“El catálogo no es una playlist. Es un activo — y lo calificamos.”", 22, GOLD, False, True),
    ("Due diligence de propiedad intelectual + valuación, con datos reales.", 15, MUT, False, False),
])

# ---------- SLIDE 2 · PROBLEMA ----------
s = slide()
kicker(s, "EL PROBLEMA")
txt(s, 0.9, 1.25, 11.5, 1.4, [("El valor de un catálogo es invisible.", 40, INK, True, False)])
bullets(s, 0.95, 2.9, 11.4, [
    "Los catálogos musicales son activos que se compran y venden (Queen $1.27 B; Hipgnosis > $4 B).",
    "Pero su valor es opaco — y depende de una higiene jurídica que nadie mide.",
    "El artista no sabe cuánto vale su catálogo, cuánto pierde en regalías, ni qué riesgos legales corre.",
], size=18, gap=16)

# ---------- SLIDE 3 · SOLUCIÓN ----------
s = slide()
kicker(s, "LA SOLUCIÓN")
txt(s, 0.9, 1.25, 11.6, 1.6, [("Diagnóstico legal + valuación + plan.", 38, INK, True, False)])
txt(s, 0.95, 2.55, 11.4, 0.8, [("Spotify dice cuánto suena un artista; el derecho, cuánto es suyo y vendible.", 17, GOLD, False, True)])
bullets(s, 0.95, 3.5, 11.4, [
    "Buscas al artista en Spotify (en vivo) → catálogo canción por canción.",
    "Cargas Spotify for Artists + estado de distribuidora + label copy → datos reales.",
    "Salida: valor de mercado + mapa de riesgos + semáforo de clearance + plan de acción.",
    "Dos vistas: catálogo (portafolio) y canción (due diligence a profundidad).",
], size=16.5, gap=12)

# ---------- SLIDE 4 · CRITERIO ----------
s = slide()
kicker(s, "EL CRITERIO DE VALUACIÓN")
txt(s, 0.9, 1.25, 11.6, 1.4, [("Calibrado con datos reales. Método de mercado.", 32, INK, True, False)])
bullets(s, 0.95, 2.6, 11.4, [
    "Valor = regalía neta anual × múltiplo  (nuevo 3–6×  ·  establecido 8–14×  ·  legendario 18–30×).",
    "Tarifa real calibrada con 2 artistas y 2 distribuidoras: ≈ $0.0013 USD por stream.",
    "El riesgo legal = dinero real NO cobrado + descuento que aplica un comprador.",
], size=16.5, gap=12)
# tarjetas de números
def card(x, name, a, b):
    box = s.shapes.add_shape(1, Inches(x), Inches(5.0), Inches(5.6), Inches(1.7))
    box.fill.solid(); box.fill.fore_color.rgb = RGBColor(0x14,0x16,0x1D); box.line.color.rgb = RGBColor(0x2A,0x2A,0x2A)
    box.shadow.inherit = False
    txt(s, x+0.25, 5.18, 5.1, 1.4, [
        (name, 16, GOLD, True, False),
        (a, 14, MUT, False, False),
        (b, 20, INK, True, False),
    ], space=3)
card(0.95, "IKONIKO  ·  10.2M streams", "Regalía real $17,615 USD/año", "→ $1.6M – $2.6M MXN")
card(6.78, "MONDARKO  ·  1.3M streams", "Regalía real $276 USD/año", "→ $15k – $26k MXN")

# ---------- SLIDE 5 · VALOR / NEGOCIO ----------
s = slide()
kicker(s, "EL VALOR")
txt(s, 0.9, 1.25, 11.6, 1.5, [("El motor de diagnóstico de un despacho de PI musical.", 30, INK, True, False)])
bullets(s, 0.95, 2.7, 11.4, [
    "Para el ARTISTA: claridad de cuánto vale su catálogo y un plan para crecerlo.",
    "Para el DESPACHO (Armetis): la 1ª reunión se vuelve una lista de servicios justificada con números — registros INDAUTOR, máster, reserva, marca, SACM.",
    "Para el INVERSIONISTA / sello: due diligence antes de comprar o dar un adelanto.",
], size=17, gap=14)
txt(s, 0.95, 6.0, 11.4, 1.0, [
    ("Mercado opaco → traemos transparencia + rigor legal.", 18, GOLD, True, False),
    ("Lo único en México que une finanzas y derecho de propiedad intelectual musical.", 14, MUT, False, True),
], space=4)

out = "/Users/diegohumbertocruzlinares/Documents/Armetis Legal/Hackaton/ARMETIS - Pitch Hackathon.pptx"
prs.save(out)
print("OK ->", out)
print("slides:", len(prs.slides._sldIdLst))

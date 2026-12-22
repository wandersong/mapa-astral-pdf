#!/usr/bin/env python3
"""
Gera o PDF do mapa astral a partir de um arquivo JSON com o conteúdo da leitura.

Uso:
  python gerar_pdf.py conteudo.json "Mapa Astral de Fulana.pdf"

Formato do JSON (veja exemplos/conteudo_exemplo.json):
{
  "titulo": "Mapa Astral de Fulana",
  "subtitulo": "Leitura pela astrologia tradicional",
  "linha_signos": "Sol em Virgem · Lua em Virgem · Ascendente em Sagitário",
  "nota_nascimento": "Nascimento estimado: 17 de setembro de 1982, por volta das 10h45",
  "aviso": "Texto pequeno da capa...",
  "imagem_mapa": "caminho/para/mapa.png",      (opcional)
  "rodape": "Mapa Astral de Fulana · Astrologia tradicional",
  "secoes": [
    {"titulo": "1. Resumo do mapa", "blocos": [
        {"tipo": "paragrafo", "texto": "Pode usar <b>negrito</b> e <i>itálico</i>."},
        {"tipo": "subtitulo", "texto": "..."},
        {"tipo": "pergunta", "texto": "Quais são as qualidades?"},
        {"tipo": "lista", "itens": ["...", "..."]},
        {"tipo": "destaque", "texto": "Caixa colorida"},
        {"tipo": "pequeno", "texto": "Observação em letra menor"},
        {"tipo": "tabela", "linhas": [["Cab 1", "Cab 2"], ["a", "b"]], "larguras_cm": [5, 11.5]}
    ]}
  ]
}
Cada seção começa numa página nova. O sumário é gerado automaticamente.
"""
import json
import os
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

# ---------------------------------------------------------------------------
# Fontes: usa DejaVu ou outra TTF com acentos se existir; senão, Helvetica.
# ---------------------------------------------------------------------------
CANDIDATAS = [
    ("/usr/share/fonts/truetype/dejavu/", "DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans-Oblique.ttf", "DejaVuSans-BoldOblique.ttf"),
    ("/Library/Fonts/", "Arial.ttf", "Arial Bold.ttf", "Arial Italic.ttf", "Arial Bold Italic.ttf"),
    ("/System/Library/Fonts/Supplemental/", "Arial.ttf", "Arial Bold.ttf", "Arial Italic.ttf", "Arial Bold Italic.ttf"),
    ("C:/Windows/Fonts/", "arial.ttf", "arialbd.ttf", "ariali.ttf", "arialbi.ttf"),
]
FONTE, FONTE_B = "Helvetica", "Helvetica-Bold"
for pasta, n, b, i, bi in CANDIDATAS:
    if all(os.path.exists(os.path.join(pasta, f)) for f in (n, b, i, bi)):
        pdfmetrics.registerFont(TTFont("F", os.path.join(pasta, n)))
        pdfmetrics.registerFont(TTFont("FB", os.path.join(pasta, b)))
        pdfmetrics.registerFont(TTFont("FI", os.path.join(pasta, i)))
        pdfmetrics.registerFont(TTFont("FBI", os.path.join(pasta, bi)))
        registerFontFamily("F", normal="F", bold="FB", italic="FI", boldItalic="FBI")
        FONTE, FONTE_B = "F", "FB"
        break

AZUL = colors.HexColor("#2E2A5A")
DOURADO = colors.HexColor("#B08D3C")
CLARO = colors.HexColor("#F1EFF8")

st = {
    "body": ParagraphStyle("body", fontName=FONTE, fontSize=10.5, leading=15.5, spaceAfter=7),
    "small": ParagraphStyle("small", fontName=FONTE, fontSize=9, leading=12.5, spaceAfter=6, textColor=colors.HexColor("#555555")),
    "bul": ParagraphStyle("bul", fontName=FONTE, fontSize=10.5, leading=15.5, leftIndent=14, bulletIndent=3, spaceAfter=4),
    "h1": ParagraphStyle("h1", fontName=FONTE_B, fontSize=17, leading=22, textColor=AZUL, spaceBefore=4, spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName=FONTE_B, fontSize=12.5, leading=17, textColor=AZUL, spaceBefore=10, spaceAfter=5),
    "q": ParagraphStyle("q", fontName=FONTE_B, fontSize=11, leading=15, textColor=DOURADO, spaceBefore=8, spaceAfter=4),
    "title": ParagraphStyle("title", fontName=FONTE_B, fontSize=24, leading=30, textColor=AZUL, alignment=TA_CENTER, spaceAfter=8),
    "sub": ParagraphStyle("sub", fontName=FONTE, fontSize=12, leading=17, textColor=DOURADO, alignment=TA_CENTER, spaceAfter=6),
    "box": ParagraphStyle("box", fontName=FONTE, fontSize=10.5, leading=15.5, backColor=CLARO, borderPadding=8,
                          borderColor=CLARO, borderWidth=0.5, spaceBefore=6, spaceAfter=12),
    "cell": ParagraphStyle("cell", fontName=FONTE, fontSize=9, leading=12),
    "cellb": ParagraphStyle("cellb", fontName=FONTE_B, fontSize=9, leading=12, textColor=colors.white),
}
LARGURA_UTIL = A4[0] - 4.4 * cm


def tabela(linhas, larguras_cm=None):
    ncol = len(linhas[0])
    if larguras_cm:
        larg = [w * cm for w in larguras_cm]
    else:
        larg = [LARGURA_UTIL / ncol] * ncol
    data = [[Paragraph(str(c), st["cellb"] if r == 0 else st["cell"]) for c in row] for r, row in enumerate(linhas)]
    t = Table(data, colWidths=larg, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), AZUL),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, CLARO]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CCCCDD")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def bloco(b, story):
    tipo = b.get("tipo", "paragrafo")
    if tipo == "paragrafo":
        story.append(Paragraph(b["texto"], st["body"]))
    elif tipo == "subtitulo":
        story.append(Paragraph(b["texto"], st["h2"]))
    elif tipo == "pergunta":
        story.append(Paragraph(b["texto"], st["q"]))
    elif tipo == "lista":
        for item in b["itens"]:
            story.append(Paragraph(item, st["bul"], bulletText="•"))
    elif tipo == "destaque":
        story.append(Paragraph(b["texto"], st["box"]))
    elif tipo == "pequeno":
        story.append(Paragraph(b["texto"], st["small"]))
    elif tipo == "tabela":
        story.append(tabela(b["linhas"], b.get("larguras_cm")))
        story.append(Spacer(1, 10))
    else:
        raise ValueError(f"Tipo de bloco desconhecido: {tipo}")


def gerar(conteudo, saida, base_dir="."):
    story = []
    story.append(Spacer(1, 1 * cm))
    story.append(Paragraph(conteudo["titulo"], st["title"]))
    if conteudo.get("subtitulo"):
        story.append(Paragraph(conteudo["subtitulo"], st["sub"]))
    img = conteudo.get("imagem_mapa")
    if img:
        caminho = img if os.path.isabs(img) else os.path.join(base_dir, img)
        if os.path.exists(caminho):
            from PIL import Image as PILImage
            w, h = PILImage.open(caminho).size
            largura = 12 * cm
            altura = largura * h / w
            if altura > 13 * cm:
                altura = 13 * cm
                largura = altura * w / h
            story.append(Spacer(1, 0.3 * cm))
            story.append(Image(caminho, width=largura, height=altura))
            story.append(Spacer(1, 0.3 * cm))
        else:
            print(f"Aviso: imagem não encontrada ({caminho}); a capa sairá sem o mapa.")
    if conteudo.get("linha_signos"):
        story.append(Paragraph(conteudo["linha_signos"], st["sub"]))
    if conteudo.get("nota_nascimento"):
        story.append(Paragraph(conteudo["nota_nascimento"], st["small"]))
    if conteudo.get("aviso"):
        story.append(Spacer(1, 0.2 * cm))
        story.append(Paragraph(conteudo["aviso"], st["small"]))
    story.append(PageBreak())

    secoes = conteudo["secoes"]
    if conteudo.get("sumario", True):
        story.append(Paragraph("Sumário", st["h1"]))
        for s in secoes:
            story.append(Paragraph(s["titulo"], st["bul"], bulletText=" "))
        story.append(PageBreak())

    for i, s in enumerate(secoes):
        story.append(Paragraph(s["titulo"], st["h1"]))
        for b in s.get("blocos", []):
            bloco(b, story)
        if i < len(secoes) - 1 and not s.get("sem_quebra_depois"):
            story.append(PageBreak())

    rodape = conteudo.get("rodape", conteudo["titulo"])

    def footer(c, d):
        c.saveState()
        c.setFont(FONTE, 8)
        c.setFillColor(colors.HexColor("#888888"))
        c.drawString(2 * cm, 1.2 * cm, rodape)
        c.drawRightString(A4[0] - 2 * cm, 1.2 * cm, str(d.page))
        c.restoreState()

    doc = SimpleDocTemplate(saida, pagesize=A4, leftMargin=2.2 * cm, rightMargin=2.2 * cm,
                            topMargin=2 * cm, bottomMargin=2 * cm, title=conteudo["titulo"])
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"PDF gerado: {saida}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit('Uso: python gerar_pdf.py conteudo.json "Mapa Astral de Fulana.pdf"')
    arq = sys.argv[1]
    with open(arq, encoding="utf-8") as f:
        conteudo = json.load(f)
    gerar(conteudo, sys.argv[2], base_dir=os.path.dirname(os.path.abspath(arq)))

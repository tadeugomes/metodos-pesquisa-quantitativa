# -*- coding: utf-8 -*-
"""Gera o template de projeto de pesquisa quantitativa (DOCX), padrao UFMA."""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

VINHO = RGBColor(0x8D, 0x03, 0x33)
DOURADO = RGBColor(0xD4, 0xB2, 0x77)
CINZA = RGBColor(0x55, 0x55, 0x55)
PRETO = RGBColor(0x1A, 0x1A, 0x1A)

F_TIT = "Montserrat"
F_TXT = "Source Sans Pro"

# O logotipo oficial da UFMA, se disponivel localmente. Sem ele o cabecalho sai
# so com o bloco de texto institucional, e o documento continua valido.
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LOGO = os.path.join(RAIZ, "slides", "assets", "logo-ufma.png")
if not os.path.exists(LOGO):
    LOGO = os.environ.get("LOGO_UFMA", "")

CONTENT_W = Cm(16.0)

doc = Document()

# ---------------------------------------------------------------- pagina e estilos
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(2.5), Cm(2.0)
sec.left_margin, sec.right_margin = Cm(3.0), Cm(2.0)
sec.header_distance, sec.footer_distance = Cm(1.0), Cm(1.0)

normal = doc.styles["Normal"]
normal.font.name = F_TXT
normal.font.size = Pt(11)
normal.font.color.rgb = PRETO
normal._element.rPr.rFonts.set(qn("w:eastAsia"), F_TXT)
pf = normal.paragraph_format
pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
pf.line_spacing = 1.15
pf.space_before = Pt(0)
pf.space_after = Pt(8)
pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


def _shd(el, hexcolor):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    el.append(shd)


def _pborder(p, hexcolor="8D0333", sz=6, sides=("bottom",)):
    pPr = p._p.get_or_add_pPr()
    bd = pPr.find(qn("w:pBdr"))
    if bd is None:
        bd = OxmlElement("w:pBdr")
        pPr.append(bd)
    for s in sides:
        e = OxmlElement("w:" + s)
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(sz))
        e.set(qn("w:space"), "4")
        e.set(qn("w:color"), hexcolor)
        bd.append(e)


def _keep_next(p):
    pPr = p._p.get_or_add_pPr()
    e = OxmlElement("w:keepNext")
    pPr.append(e)


def _partes(item):
    """Normaliza: uma tupla (texto, bold[, italic]) vira lista de uma parte."""
    if isinstance(item, str):
        return [(item, False)]
    if isinstance(item, (list, tuple)) and len(item) >= 2 and isinstance(item[1], bool):
        return [item]
    return list(item)


def run(p, text, size=11, bold=False, italic=False, color=PRETO, font=F_TXT, caps=False):
    r = p.add_run(text)
    r.font.name = font
    r._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    r.font.all_caps = caps
    return r


def para(text="", size=11, bold=False, italic=False, color=PRETO, font=F_TXT,
         align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=8, indent=None, left=None):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = align
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if indent is not None:
        p.paragraph_format.first_line_indent = indent
    if left is not None:
        p.paragraph_format.left_indent = left
    if text:
        run(p, text, size=size, bold=bold, italic=italic, color=color, font=font)
    return p


def rich(parts, size=11, align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=8, left=None):
    """parts: lista de (texto, bold) ou (texto, bold, italic)."""
    p = doc.add_paragraph()
    p.paragraph_format.alignment = align
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if left is not None:
        p.paragraph_format.left_indent = left
    for t in parts:
        txt, bold = t[0], t[1]
        it = t[2] if len(t) > 2 else False
        run(p, txt, size=size, bold=bold, italic=it)
    return p


def h1(num, text):
    p = doc.add_paragraph()
    p.paragraph_format.page_break_before = True
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    p.style = doc.styles["Heading 1"]
    run(p, (num + "  " if num else "") + text, size=14, bold=True, color=VINHO, font=F_TIT)
    _pborder(p, "D4B277", 8)
    _keep_next(p)
    return p


def h1_nobreak(num, text):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    p.style = doc.styles["Heading 1"]
    run(p, (num + "  " if num else "") + text, size=14, bold=True, color=VINHO, font=F_TIT)
    _pborder(p, "D4B277", 8)
    _keep_next(p)
    return p


def h2(num, text):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.style = doc.styles["Heading 2"]
    run(p, (num + "  " if num else "") + text, size=12, bold=True, color=VINHO, font=F_TIT)
    _keep_next(p)
    return p


def h3(text):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.style = doc.styles["Heading 3"]
    run(p, text, size=11, bold=True, color=PRETO, font=F_TIT)
    _keep_next(p)
    return p


def bullets(items, size=11):
    for it in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for t in _partes(it):
            txt, bold = t[0], t[1]
            it2 = t[2] if len(t) > 2 else False
            run(p, txt, size=size, bold=bold, italic=it2)


def numbers(items, size=11):
    for it in items:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for t in _partes(it):
            txt, bold = t[0], t[1]
            it2 = t[2] if len(t) > 2 else False
            run(p, txt, size=size, bold=bold, italic=it2)


def _one_cell_box(fill, border, pad_left=Cm(0.25)):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    t.autofit = False
    t.columns[0].width = CONTENT_W
    c = t.cell(0, 0)
    c.width = CONTENT_W
    tcPr = c._tc.get_or_add_tcPr()
    if fill:
        _shd(tcPr, fill)
    borders = OxmlElement("w:tcBorders")
    for s in ("top", "left", "bottom", "right"):
        e = OxmlElement("w:" + s)
        if border:
            e.set(qn("w:val"), "single")
            e.set(qn("w:sz"), "6")
            e.set(qn("w:color"), border)
        else:
            e.set(qn("w:val"), "nil")
        borders.append(e)
    tcPr.append(borders)
    mar = OxmlElement("w:tcMar")
    for s, v in (("top", 80), ("left", 120), ("bottom", 80), ("right", 120)):
        e = OxmlElement("w:" + s)
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tcPr.append(mar)
    return t, c


def caixa_info(titulo, partes, fill="F6EEF2", border="C88BA0"):
    """Caixa de instrucao. `partes` e uma lista de str (texto corrido) e de
    tuplas (texto, bold[, italic]). Uma str vazia abre novo paragrafo."""
    t, c = _one_cell_box(fill, border)
    c.paragraphs[0].text = ""

    def novo(primeiro=False):
        p = c.paragraphs[0] if primeiro else c.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        return p

    p = novo(primeiro=True)
    if titulo:
        run(p, titulo + " ", size=9.5, bold=True, color=VINHO, font=F_TIT)
    for parte in partes:
        if isinstance(parte, (list, tuple)):
            txt, bold = parte[0], parte[1]
            it2 = parte[2] if len(parte) > 2 else False
            run(p, txt, size=9.5, bold=bold, italic=it2, color=CINZA)
        elif parte == "":
            p = novo()
        else:
            run(p, parte, size=9.5, color=CINZA)
    espaco()
    return t


def caixa_exemplo(linhas, titulo="Exemplo preenchido."):
    caixa_info(titulo, linhas, fill="FBF6EC", border="D4B277")


def espaco(pts=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    run(p, "", size=pts)
    return p


def campo(rotulo=None, linhas=3, dica=None):
    """Caixa em branco para o estudante escrever."""
    if rotulo:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run(p, rotulo, size=10.5, bold=True, color=VINHO, font=F_TIT)
        if dica:
            run(p, "   " + dica, size=9, italic=True, color=CINZA)
        _keep_next(p)
    t, c = _one_cell_box(None, "BFBFBF")
    c.paragraphs[0].text = ""
    first = True
    for _ in range(linhas):
        p = c.paragraphs[0] if first else c.add_paragraph()
        first = False
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.5
        run(p, "", size=11)
    espaco()
    return t


def tabela(headers, rows, widths, fonte=None, legenda=None, header_fill="8D0333",
           size=9.5, header_size=9.5):
    if legenda:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run(p, legenda, size=10, bold=True, color=PRETO, font=F_TIT)
        _keep_next(p)
    total = sum(widths)
    scale = CONTENT_W.cm / total
    widths = [Cm(w * scale) for w in widths]
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    t.autofit = False
    for i, w in enumerate(widths):
        t.columns[i].width = w
    hdr = t.rows[0]
    trPr = hdr._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    trPr.append(th)
    for i, htxt in enumerate(headers):
        c = hdr.cells[i]
        c.width = widths[i]
        _shd(c._tc.get_or_add_tcPr(), header_fill)
        p = c.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run(p, htxt, size=header_size, bold=True,
            color=RGBColor(0xFF, 0xFF, 0xFF), font=F_TIT)
    for ri, rowdata in enumerate(rows):
        r = t.add_row()
        for i, val in enumerate(rowdata):
            c = r.cells[i]
            c.width = widths[i]
            if ri % 2 == 1:
                _shd(c._tc.get_or_add_tcPr(), "F5F5F5")
            p = c.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            for tt in _partes(val):
                txt, bold = tt[0], tt[1]
                it2 = tt[2] if len(tt) > 2 else False
                run(p, txt, size=size, bold=bold, italic=it2)
    if fonte:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(8)
        run(p, fonte, size=9, italic=True, color=CINZA)
    else:
        espaco()
    return t


def check(items, size=10.5):
    for it in items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Cm(0.4)
        p.paragraph_format.first_line_indent = Cm(-0.4)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run(p, "\u2610  ", size=12, bold=True, color=VINHO)
        for tt in _partes(it):
            txt, bold = tt[0], tt[1]
            it2 = tt[2] if len(tt) > 2 else False
            run(p, txt, size=size, bold=bold, italic=it2)


def entrega(texto):
    """Faixa que indica em qual avaliacao a etapa e cobrada."""
    t, c = _one_cell_box("8D0333", "8D0333")
    p = c.paragraphs[0]
    p.text = ""
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run(p, "ENTREGA:  ", size=9, bold=True, color=RGBColor(0xD4, 0xB2, 0x77), font=F_TIT)
    run(p, texto, size=9, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF), font=F_TIT)
    espaco()


# ---------------------------------------------------------------- cabecalho e rodape
hdr = sec.header
hdr.is_linked_to_previous = False
htab = hdr.add_table(rows=1, cols=2, width=CONTENT_W)
htab.autofit = False
htab.columns[0].width = Cm(13.3)
htab.columns[1].width = Cm(2.7)
hc0, hc1 = htab.cell(0, 0), htab.cell(0, 1)
hc0.width, hc1.width = Cm(13.3), Cm(2.7)
hp = hc0.paragraphs[0]
hp.paragraph_format.space_after = Pt(0)
hp.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
run(hp, "Ministério da Educação", size=8, font=F_TIT, color=CINZA)
hp2 = hc0.add_paragraph()
hp2.paragraph_format.space_after = Pt(0)
run(hp2, "UNIVERSIDADE FEDERAL DO MARANHÃO", size=11, bold=True, font=F_TIT, color=VINHO)
hp3 = hc0.add_paragraph()
hp3.paragraph_format.space_after = Pt(0)
run(hp3, "CENTRO DE CIÊNCIAS SOCIAIS · CURSO DE ADMINISTRAÇÃO (BACHARELADO)",
    size=7.5, font=F_TIT, color=CINZA)
hp4 = hc0.add_paragraph()
hp4.paragraph_format.space_after = Pt(0)
run(hp4, "MÉTODOS E TÉCNICAS DE PESQUISA QUANTITATIVA", size=7.5, font=F_TIT, color=CINZA)
hpl = hc1.paragraphs[0]
hpl.paragraph_format.space_after = Pt(0)
hpl.alignment = WD_ALIGN_PARAGRAPH.RIGHT
if os.path.exists(LOGO):
    hpl.add_run().add_picture(LOGO, height=Cm(1.9))
hsep = hdr.add_paragraph()
hsep.paragraph_format.space_before = Pt(2)
hsep.paragraph_format.space_after = Pt(0)
run(hsep, "", size=1)
_pborder(hsep, "8D0333", 8)

ftr = sec.footer
ftr.is_linked_to_previous = False
fp = ftr.paragraphs[0]
fp.paragraph_format.space_before = Pt(0)
fp.paragraph_format.space_after = Pt(0)
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
run(fp, "Template de projeto de pesquisa quantitativa  ·  Prof. Dr. Tadeu Gomes Teixeira  "
        "·  UFMA  ·  SEMPRE+ QUALIDADE INOVAÇÃO INCLUSÃO  ·  pág. ",
    size=7.5, color=CINZA, font=F_TIT)
fld = OxmlElement("w:fldSimple")
fld.set(qn("w:instr"), "PAGE")
fr = OxmlElement("w:r")
frPr = OxmlElement("w:rPr")
sz = OxmlElement("w:sz")
sz.set(qn("w:val"), "15")
frPr.append(sz)
fr.append(frPr)
ft = OxmlElement("w:t")
ft.text = "1"
fr.append(ft)
fld.append(fr)
fp._p.append(fld)

# ================================================================ CAPA
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(30)
p.paragraph_format.space_after = Pt(0)
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
run(p, "TEMPLATE  ·  PREENCHIMENTO GUIADO", size=10, bold=True, color=DOURADO, font=F_TIT)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(4)
p.paragraph_format.space_after = Pt(0)
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
run(p, "Projeto de pesquisa", size=30, bold=True, color=VINHO, font=F_TIT)
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
run(p, "quantitativa", size=30, bold=True, color=VINHO, font=F_TIT)
_pborder(p, "D4B277", 12)

para("Este documento acompanha o projeto da escolha do tema à apresentação dos resultados. Cada "
     "etapa traz a orientação de preenchimento, um exemplo e um campo de resposta.",
     size=12, color=CINZA, after=18)

campo("IDENTIFICAÇÃO", linhas=1, dica="nome completo")
campo(None, linhas=1, dica=None)

tabela(
    ["Campo", "Preencha aqui"],
    [["Nome completo", ""],
     ["Matrícula", ""],
     ["Curso e período", ""],
     ["Semestre", ""],
     ["Título provisório do projeto", ""],
     ["Tema escolhido", ""],
     ["Base de dados principal", ""],
     ["Data da 1ª versão", ""],
     ["Data da versão final", ""],
     ["Link do notebook no Colab", ""]],
    [5, 11], legenda="Quadro de identificação")

para("Marque a versão que está sendo entregue:", size=10.5, after=4)
check([[("1ª versão", True), (" (aula 6, AV1): etapas 0 a 5 e 7 preenchidas", False)],
       [("2ª versão", True), (" (aula 10, AV2): etapas 6 a 10 preenchidas e etapas anteriores revisadas", False)],
       [("Versão final", True), (" (aula 14, AV3): documento completo, com os resultados", False)]])

# ================================================================ COMO USAR
h1("", "Orientações de preenchimento")

para("Este documento é o formulário do projeto de pesquisa. O estudante registra em cada campo as "
     "decisões tomadas ao longo da disciplina, do tema à comunicação dos resultados. As "
     "definições necessárias ao preenchimento estão repetidas aqui, e o livro da disciplina traz a "
     "explicação completa de cada conceito.")

h2("", "Os três tipos de caixa")

caixa_info("Orientação.", [
    "Cada seção começa com uma caixa em vinho. Ela informa o conteúdo esperado no campo, o que "
    "não é aceito e o erro mais comum."])

caixa_exemplo([
    "A caixa em dourado traz um exemplo completo, elaborado com as bases da disciplina. Use o "
    "exemplo como referência de extensão e de precisão. O conteúdo deve ser o do seu projeto."])

campo("CAMPO DE RESPOSTA", linhas=2, dica="escreva aqui")

para("As caixas de borda cinza são destinadas à sua resposta. Escreva em frases completas, que "
     "poderão ser aproveitadas na redação do relatório final.")

h2("", "Regras da disciplina aplicadas ao projeto")

numbers([
    [("A IA explica, o código calcula e o estudante confere e escreve.", True),
     (" Todo número deste documento deve ter origem em uma célula executada por você. O uso de "
      "assistente de IA é registrado na etapa 16.", False)],
    [("Todo número é acompanhado de uma frase de interpretação.", True),
     (" A frase completa contém os quatro elementos da etapa 12, que são o tamanho do resultado, "
      "os casos, a incerteza e o limite da conclusão.", False)],
    [("Verbos de causa exigem sorteio dos grupos.", True),
     (" Em dados observacionais, evite “causa”, “provoca” e “faz aumentar”. Use “está associado "
      "a”, “é maior em” ou “acompanha”.", False)],
])

h2("", "Calendário das entregas")

tabela(
    ["Aula", "Avaliação", "Etapas avaliadas", "Peso"],
    [["6", "AV1",
      "Etapas 0 a 5 e 7, com tema, problema, justificativa, objetivos, hipóteses, variáveis e "
      "base escolhida, com a célula de carga em funcionamento. Inclui a versão preliminar da "
      "matriz de amarração (etapa 10)", "1/3"],
     ["10", "AV2",
      "Etapas 6 a 10 revisadas, com delineamento, fonte avaliada pelos seis critérios, população "
      "e amostra com o tamanho calculado, instrumento (se houver) e versão final da matriz de "
      "amarração", "1/3"],
     ["14", "AV3",
      "Documento completo, com as etapas 11 a 17, que incluem o plano de análise executado, os "
      "quatro elementos dos resultados, a discussão, as limitações, o registro de IA e a "
      "apresentação de 3 a 5 minutos",
      "1/3"],
     ["15", "Prova final",
      "Sem entrega do projeto. A prova avalia decisões semelhantes às do projeto, como a escolha "
      "da medida, a escolha do teste e a interpretação do resultado", "Não se aplica"]],
    [1.4, 2.6, 10.2, 1.4], legenda="Quadro 1. Etapas avaliadas em cada entrega")

caixa_info("Atenção ao prazo da etapa 7.", [
    "A inadequação da base é o motivo mais frequente de reformulação dos projetos. Em geral, a "
    "base contém a variável desejada, mas para outro período ou outro território. Preencha a "
    "etapa 7 até a aula 4, antes de definir a versão final do problema. Depois da aula 13, não há "
    "prazo para substituir a base."])

h2("", "Procedimentos iniciais")

bullets([
    [("Salve uma cópia deste arquivo com o seu nome", True),
     (" (por exemplo, "
      "“Projeto_MariaSilva.docx”) e mantenha uma versão por entrega. Preserve as versões "
      "anteriores, porque os comentários do professor são feitos sobre elas.", False)],
    [("Preencha o documento com o notebook da aula aberto.", True),
     (" Quase todo campo numérico deste documento tem uma célula correspondente no Colab. O "
      "notebook registra o cálculo, e o documento registra a frase.", False)],
    [("Preencha todos os campos.", True),
     (" Quando um campo não se aplicar ao projeto, o que é comum nas etapas 8 e 9, escreva “não "
      "se aplica” e apresente o motivo em uma linha. O campo vazio é avaliado como resposta "
      "ausente.",
      False)],
])

# ================================================================ ETAPA 0
h1("Etapa 0", "Escolha do tema")
entrega("AV1, aula 6. Rascunho discutido na aula 3.")

caixa_info("Orientação.", [
    "Indique um tema da lista da disciplina ou proponha outro. Tema e problema são diferentes. "
    "“Sobrevivência de empresas” é um tema, e “empresas de maior porte sobrevivem mais?” é um "
    "problema. Nesta etapa, informe o tema e o motivo pelo qual ele pode ser pesquisado com os "
    "recursos da disciplina."])

h2("0.1", "Lista de temas")

para("Os temas abaixo estão aprovados e têm base pública acessível pelos notebooks da disciplina. "
     "Outros temas são aceitos quando a base é pública, pode ser carregada por API ou arquivo "
     "aberto e a célula de carga funciona.", after=6)

tabela(
    ["Tema", "Fonte principal", "Exemplo de problema"],
    [["Sobrevivência de empresas por porte ou setor", "Demografia das Empresas (SIDRA 9949)",
      "Empresas empregadoras de maior porte sobrevivem mais que as de menor porte?"],
     ["Estrutura empresarial do Maranhão vs. Brasil", "CEMPRE (SIDRA 9582)",
      "A economia maranhense é mais concentrada em comércio?"],
     ["Preço de combustíveis por município", "ANP, SHPC (dados abertos)",
      "O preço da gasolina difere entre os municípios do Maranhão?"],
     ["Inflação e inadimplência", "SGS/BCB (433, 21086)",
      "A inadimplência PJ acompanha a inflação?"],
     ["Crédito e inadimplência empresarial", "SGS/BCB (20543, 21086)",
      "A inadimplência PJ sobe quando o crédito encarece?"],
     ["Universo de empresas por município e atividade", "Receita Federal (CNPJ) e CEMPRE",
      "Quantas empresas do comércio há em São Luís, e como isso se compara ao estado?"],
     ["Setor de serviços: emprego e receita", "PAS (SIDRA 2325–2330)",
      "Que segmento de serviços mais emprega por real de receita?"],
     ["Rentabilidade de companhias abertas por setor", "CVM (dados abertos DFP)",
      "As margens diferem sistematicamente entre setores?"],
     ["Endividamento e desempenho de empresas listadas", "CVM (dados abertos DFP)",
      "Empresas mais endividadas são menos rentáveis?"]],
    [6, 4.5, 6.5], legenda="Quadro 2. Temas da disciplina")

h2("0.2", "Tema do projeto")

campo("TEMA ESCOLHIDO", linhas=2, dica="uma linha, em substantivos, sem forma de pergunta")

campo("MOTIVO DA ESCOLHA", linhas=3,
      dica="duas ou três frases, com motivo pessoal, profissional ou acadêmico")

campo("DESTINATÁRIO DO RESULTADO", linhas=3,
      dica="gestor, órgão, empresa ou política pública, com a decisão que o resultado orientaria")

h2("0.3", "Perguntas de triagem")

para("Responda às três perguntas. A resposta “não” indica o que precisa ser resolvido antes da "
     "etapa 1.", after=6)

tabela(
    ["Pergunta de triagem", "Sim / Não", "Se “não”, o que falta"],
    [["Existe uma base pública com a variável central deste tema?", "", ""],
     ["Essa base cobre o território e o período de interesse?", "", ""],
     ["É possível indicar a tabela ou o gráfico que responderia à pergunta?", "", ""]],
    [8, 2.2, 5.8])

# ================================================================ ETAPA 1
h1("Etapa 1", "Do tema ao problema de pesquisa")
entrega("AV1, aula 6. As demais etapas dependem deste campo.")

caixa_info("Orientação.", [
    "Apresente o problema em forma de pergunta e verifique se ele atende às seis regras de Gil "
    "(2022, seção 2.3). O problema de pesquisa se refere a fatos observáveis. Perguntas com “é "
    "melhor” ou “deveria” são normativas e não podem ser respondidas por uma base de dados."])

h2("1.1", "Delimitação progressiva do tema")

para("Preencha as quatro linhas na ordem. Cada linha delimita a anterior, e a última contém o "
     "problema de pesquisa.", after=6)

tabela(
    ["Etapa", "Definição", "Exemplo", "Seu projeto"],
    [["1. Tema", "Área de interesse, em substantivos", "Sobrevivência de empresas", ""],
     ["2. Tema delimitado", "Tema com população, território e período",
      "Empresas empregadoras do comércio, Maranhão, coortes a partir de 2018", ""],
     ["3. Pergunta ampla", "Pergunta ainda sem variáveis definidas",
      "O que explica a sobrevivência das empresas?", ""],
     ["4. Problema", "Pergunta precisa, com variáveis mensuráveis",
      "Empresas empregadoras de maior porte sobrevivem mais, em três anos, que as de menor "
      "porte?", ""]],
    [2.5, 3.5, 5.5, 4.5], legenda="Quadro 3. Delimitação do tema ao problema")

h2("1.2", "Delimitação em quatro dimensões")

caixa_info("Orientação.", [
    "A regra 5 de Gil exige o problema delimitado a uma dimensão viável. A delimitação informa a "
    "população, o território, o período e o aspecto estudado. Descreva cada dimensão com termos "
    "presentes na base, como “empresas com CNPJ ativo”."])

tabela(
    ["Dimensão", "Pergunta correspondente", "Exemplo", "Seu projeto"],
    [["População", "Quem são os casos? Qual é a unidade de observação?",
      "Empresas empregadoras do comércio (seção G da CNAE)", ""],
     ["Território", "Qual é o recorte geográfico?", "Maranhão", ""],
     ["Período", "Quais são os anos ou meses?", "Coortes de 2018 a 2021", ""],
     ["Aspecto", "Que característica do fenômeno será estudada?",
      "Sobrevivência em três anos", ""]],
    [2.5, 4.5, 4.5, 4.5], legenda="Quadro 4. Delimitação em quatro dimensões")

h2("1.3", "Problema de pesquisa")

campo("PROBLEMA EM FORMA DE PERGUNTA", linhas=3,
      dica="uma frase, terminada em ponto de interrogação")

caixa_exemplo([
    "“Empresas empregadoras de maior porte do comércio maranhense sobrevivem mais, ao fim de "
    "três anos, que as de menor porte?”"])

h2("1.4", "Verificação pelas seis regras de Gil")

para("Para cada regra, marque a caixa e apresente a justificativa na coluna da direita. A marcação "
     "sem justificativa não é considerada.", after=6)

tabela(
    ["#", "Regra (Gil, 2022, seção 2.3)", "Significado",
     "☐", "Justificativa"],
    [["1", "Formulado como pergunta",
      "“Vou pesquisar o desemprego” indica um tema. “Em que setores o desemprego é mais alto?” é "
      "um problema", "", ""],
     ["2", "Claro e preciso",
      "Termos do cotidiano são ambíguos (“organização”, “desempenho”) e precisam de definição "
      "operacional, com a forma de medida", "", ""],
     ["3", "Com base empírica",
      "Refere-se a fatos observáveis, sem juízo de valor (“é melhor?”, “deve?”)", "", ""],
     ["4", "Suscetível de solução",
      "Existem técnica e dados disponíveis para responder à pergunta", "", ""],
     ["5", "Delimitado a uma dimensão viável",
      "População, território, período e aspecto definidos conforme os meios disponíveis", "",
      ""],
     ["6", "Ético",
      "Respeito aos participantes, avaliação de riscos e benefícios e relevância social "
      "(Res. CNS 466/2012)", "", ""]],
    [0.7, 3.2, 6.0, 0.8, 5.3], legenda="Quadro 5. Verificação pelas seis regras")

caixa_info("Critério para as regras 4 e 5.", [
    "O problema atende às duas regras quando é possível indicar ",
    ("a tabela ou a base que responde à pergunta", True),
    ", com o nome da fonte e o período. Sem essa indicação, retome a etapa 0.3 antes de reescrever "
    "a pergunta."])

campo("TABELA OU BASE QUE RESPONDE À PERGUNTA", linhas=2,
      dica="nome da fonte, tabela ou código, e período disponível")

h2("1.5", "Definições operacionais")

caixa_info("Orientação.", [
    "Definição operacional é a que indica ", ("como o fenômeno é medido", True),
    ". A expressão “empresa com inovação” é ambígua, e “empresa que declarou à PINTEC produto novo no "
    "triênio” é uma definição operacional. Inclua também os termos de uso comum, como “porte”, "
    "“desempenho” e “sobrevivência”, que admitem mais de uma medida."])

tabela(
    ["Termo da pergunta", "Definição operacional", "Forma de medida",
     "Coluna ou série na base"],
    [["Porte (exemplo)", "Faixa de pessoal ocupado assalariado declarada no CEMPRE",
      "Faixa ordinal de 0 a 4, de 5 a 9, …, 500 ou mais",
      "faixa_pessoal, SIDRA 9949"],
     ["", "", "", ""], ["", "", "", ""]],
    [3.2, 4.6, 4.2, 4.0], legenda="Quadro 6. Definições operacionais")

h2("1.6", "Exemplos de reformulação do problema")

para("Compare o seu problema com a primeira coluna. Em caso de semelhança, reescreva-o antes de "
     "passar à etapa 2.", after=6)

tabela(
    ["Formulação inadequada", "Motivo", "Formulação adequada"],
    [["O crédito é bom para as empresas?",
      "Expressa juízo de valor e não contém variável mensurável",
      "A inadimplência PJ sobe quando a taxa média de juros do crédito PJ sobe?"],
     ["Como melhorar a gestão das empresas maranhenses?",
      "Propõe uma intervenção, sem relação entre variáveis a investigar",
      "A margem líquida difere entre os setores das companhias abertas?"],
     ["O que explica o preço dos combustíveis?",
      "É amplo e exigiria várias bases",
      "O preço médio da gasolina difere entre a Ilha de São Luís e o interior do Maranhão?"],
     ["Empresas com inovação são melhores?",
      "Usa dois termos ambíguos, sem definição operacional",
      "Empresas que declararam produto novo à PINTEC têm receita média maior?"]],
    [4.2, 4.2, 7.6], legenda="Quadro 7. Formulações inadequadas e reformulação correspondente")

# ================================================================ ETAPA 2
h1("Etapa 2", "Justificativa e literatura")
entrega("AV1, aula 6.")

caixa_info("Orientação.", [
    "Explique a relevância da pergunta e o conhecimento já disponível sobre ela. São exigidas pelo "
    "menos três referências, com a indicação do que cada uma responde e do que deixa em aberto. A "
    "justificativa demonstra que a resposta orienta uma decisão."])

h2("2.1", "Relevância e viabilidade")

campo("RELEVÂNCIA PRÁTICA", linhas=3,
      dica="decisão de gestão ou de política pública que a resposta orienta")

campo("RELEVÂNCIA ACADÊMICA", linhas=3,
      dica="lacuna, divergência ou falta de evidência local que a pesquisa aborda")

campo("VIABILIDADE", linhas=3,
      dica="condições para concluir a pesquisa em um semestre, com a base e as ferramentas disponíveis")

h2("2.2", "Referências sobre o problema")

tabela(
    ["Autor (ano)", "Pergunta da obra", "Resultado principal, em uma frase",
     "Uso no projeto"],
    [["", "", "", ""], ["", "", "", ""], ["", "", "", ""]],
    [2.8, 4.0, 5.2, 4.0], legenda="Quadro 8. Referências mínimas",
    fonte="Neste quadro, informe autor e ano. A referência completa em ABNT fica na etapa 15.")

h2("2.3", "Lacuna da literatura")

campo("O QUE A LITERATURA JÁ RESPONDE", linhas=3)
campo("CONTRIBUIÇÃO DA PESQUISA", linhas=3,
      dica="pode ser o recorte, como a ausência de estudos sobre o Maranhão ou sobre o período")

# ================================================================ ETAPA 3
h1("Etapa 3", "Objetivos")
entrega("AV1, aula 6.")

caixa_info("Orientação.", [
    "Informe um objetivo geral, que corresponde ao problema na forma de ação de pesquisa, e de dois "
    "a quatro objetivos específicos, que correspondem às etapas necessárias para alcançá-lo. Cada "
    "objetivo começa por um verbo no infinitivo."])

h2("3.1", "Escolha dos verbos")

tabela(
    ["Verbos de pesquisa ✓", "Verbos vagos ✗", "Verbos de intervenção ✗"],
    [["descrever, identificar, comparar, verificar, avaliar, analisar, mensurar, estimar, "
      "testar, relacionar",
      "pesquisar, entender, conhecer, estudar, abordar, refletir sobre",
      "conscientizar, melhorar, propor soluções, implantar, otimizar, capacitar"]],
    [5.5, 5.0, 5.5], legenda="Quadro 9. Três grupos de verbos")

para("Gil (2022) recomenda verbos com poucas interpretações possíveis. O verbo vago não informa o "
     "resultado que será entregue. O verbo de intervenção indica uma ação sobre a realidade, que "
     "pode se apoiar na pesquisa depois que a pergunta for respondida.")

h2("3.2", "Objetivo geral")

campo("OBJETIVO GERAL", linhas=2,
      dica="verbo de pesquisa + aspecto + população + território + período")

caixa_exemplo([
    "“Comparar as taxas de sobrevivência em três anos entre empresas empregadoras de maior e "
    "de menor porte no comércio maranhense, nas coortes de 2018 a 2021.”"])

h2("3.3", "Objetivos específicos")

caixa_info("Orientação.", [
    "Informe de dois a quatro objetivos específicos. Em conjunto, eles devem ser suficientes para "
    "alcançar o objetivo geral. Uma sequência frequente começa por um objetivo descritivo (etapa "
    "11.1), seguido de um inferencial (etapa 11.3) e de um terceiro com modelo (etapa 11.4)."])

campo("OBJETIVO ESPECÍFICO 1", linhas=2)
campo("OBJETIVO ESPECÍFICO 2", linhas=2)
campo("OBJETIVO ESPECÍFICO 3", linhas=2)
campo("OBJETIVO ESPECÍFICO 4 (se houver)", linhas=2)

h2("3.4", "Verificação dos objetivos")

check([
    "Cada objetivo começa por um verbo de pesquisa do Quadro 9.",
    "O objetivo geral corresponde exatamente ao problema da etapa 1.3.",
    "Em conjunto, os objetivos específicos cumprem o geral, dentro do que a base permite.",
    "Os dados necessários a cada objetivo estão disponíveis na base (etapa 7).",
    "Os objetivos se limitam à investigação, sem proposta de intervenção, melhoria ou solução.",
])

# ================================================================ ETAPA 4
h1("Etapa 4", "Hipóteses")
entrega("AV1, aula 6, com revisão na AV2.")

caixa_info("Orientação.", [
    "Apresente a resposta provisória ao problema, enunciada antes da consulta ao resultado. A "
    "hipótese é uma ", ("afirmação sobre a relação entre duas variáveis", True),
    ", com direção declarada. Projetos descritivos podem dispensar a hipótese. Projetos que "
    "comparam grupos ou avaliam associação exigem hipótese, porque o teste estatístico depende "
    "dela."])

h2("4.1", "Hipóteses do projeto")

tabela(
    ["#", "Enunciado da hipótese", "Variável independente", "Variável dependente",
     "Direção esperada"],
    [["H1 (ex.)", "Quanto maior a faixa de pessoal, maior a taxa de sobrevivência em 3 anos",
      "Faixa de pessoal (ordinal)", "Taxa de sobrevivência (razão)", "Positiva"],
     ["H1", "", "", "", ""], ["H2", "", "", "", ""], ["H3", "", "", "", ""]],
    [1.2, 5.2, 3.2, 3.2, 2.2], legenda="Quadro 10. Hipóteses do projeto")

h2("4.2", "Requisitos da hipótese aplicável")

para("Verifique se cada hipótese atende aos seis requisitos (GIL, 2022, seção 3.4). A hipótese que "
     "não atende a um deles não pode ser testada com os recursos da disciplina.", after=6)

check([
    [("Conceitualmente clara.", True),
     (" Os termos têm definição operacional (etapa 1.5).", False)],
    [("Referida a fatos empíricos.", True),
     (" O enunciado não contém juízo de valor, como em “as empresas deveriam”.", False)],
    [("Específica.", True),
     (" O enunciado informa as variáveis, a população e a direção da relação.", False)],
    [("Relacionada a técnicas disponíveis.", True),
     (" Existe um teste adequado entre os estudados nas aulas 11 a 13.", False)],
    [("Relacionada a uma teoria.", True),
     (" A hipótese tem origem em uma leitura, em uma observação ou em uma experiência.", False)],
    [("Verificável com os dados disponíveis.", True),
     (" As duas variáveis existem na base da etapa 7, no mesmo recorte.", False)],
])

h2("4.3", "Defeitos comuns e correção")

tabela(
    ["Defeito", "Exemplo", "Correção"],
    [["Tautologia, em que a hipótese é verdadeira por definição",
      "“Empresas que sobrevivem têm mais chance de continuar abertas”",
      "“Empresas de maior porte sobrevivem mais em três anos”"],
     ["Impossibilidade de refutação, porque nenhum dado a contraria",
      "“O porte influencia de alguma forma a sobrevivência”",
      "“A taxa de sobrevivência cresce com a faixa de pessoal”"],
     ["Juízo de valor",
      "“Empresas pequenas são mal geridas”",
      "“Empresas de menor porte têm taxa de sobrevivência menor”"]],
    [4.5, 5.8, 5.7], legenda="Quadro 11. Defeitos de hipótese")

h2("4.4", "Projeto sem hipótese")

campo("JUSTIFICATIVA PARA A AUSÊNCIA DE HIPÓTESE", linhas=3,
      dica="somente para projetos descritivos, com a pergunta que substitui a hipótese")

h2("4.5", "Hipótese estatística")

caixa_info("Preenchimento depois da aula 10.", [
    "O teste estatístico usa um par de hipóteses. A hipótese nula afirma a ausência de diferença "
    "ou de associação. A hipótese alternativa corresponde à hipótese da etapa 4.1. O teste decide "
    "se a nula é rejeitada, sem comprovar a alternativa."])

tabela(
    ["Hipótese", "Hipótese nula (H₀)", "Hipótese alternativa (H₁)", "Nível de significância"],
    [["H1 (ex.)", "As taxas médias de sobrevivência são iguais entre as faixas de porte",
      "As taxas médias diferem entre as faixas de porte", "α = 0,05"],
     ["H1", "", "", ""], ["H2", "", "", ""], ["H3", "", "", ""]],
    [2.3, 4.8, 4.8, 3.1], legenda="Quadro 12. Hipóteses estatísticas")

# ================================================================ ETAPA 5
h1("Etapa 5", "Variáveis e níveis de mensuração")
entrega("AV1, aula 6.")

caixa_info("Orientação.", [
    "Liste todas as variáveis do projeto, com o nível de mensuração de cada uma. O ",
    ("nível de mensuração define as medidas permitidas", True),
    ". O cálculo de média ou de mediana em uma variável nominal é um erro. Uma variável contínua "
    "precisa ser agrupada em faixas antes da tabela de frequência. Preencha o quadro com a base "
    "aberta."])

h2("5.1", "Nível de mensuração e medida adequada")

tabela(
    ["Nível", "Característica", "Exemplo", "Medida de tendência central", "Uso inadequado"],
    [["Nominal", "Categorias sem ordem", "Setor, UF, bandeira do posto",
      "Moda", "Média, mediana, desvio padrão"],
     ["Ordinal", "Categorias com ordem, sem intervalo constante",
      "Faixa de pessoal, escala de concordância", "Moda, mediana",
      "Média (com ressalva), desvio padrão"],
     ["Intervalar", "Intervalos constantes, zero arbitrário", "Temperatura, escore z",
      "Média, mediana, moda", "Razões (“duas vezes mais”)"],
     ["Razão", "Intervalos constantes e zero absoluto", "Receita, preço, número de empregados",
      "Média, mediana, moda", "Tabela de frequência sem faixas"]],
    [1.8, 4.0, 3.6, 3.0, 3.6], legenda="Quadro 13. Nível de mensuração e medida adequada")

h2("5.2", "Variáveis do projeto")

tabela(
    ["Variável", "Papel", "Nível", "Unidade", "Coluna na base", "Estatística prevista"],
    [["Taxa de sobrevivência (ex.)", "Dependente", "Razão", "%", "taxa_sobrev_3a",
      "Média, desvio padrão, teste t"],
     ["Faixa de pessoal (ex.)", "Independente", "Ordinal", "Faixa", "faixa_pessoal",
      "Moda, mediana, qui-quadrado"],
     ["", "", "", "", "", ""], ["", "", "", "", "", ""], ["", "", "", "", "", ""],
     ["", "", "", "", "", ""], ["", "", "", "", "", ""], ["", "", "", "", "", ""]],
    [3.0, 2.7, 1.8, 2.2, 2.6, 3.7],
    legenda="Quadro 14. Variáveis, níveis e estatísticas previstas",
    fonte="Papel: dependente (resposta), independente (explicativa) ou de controle. "
          "Nível: nominal, ordinal, intervalar ou de razão.")

h2("5.3", "Verificação das variáveis")

check([
    "Cada variável tem nome, nível, unidade e a coluna exata da base.",
    "A variável dependente é a que o problema de pesquisa procura explicar.",
    "Todas as estatísticas previstas são adequadas ao nível da variável (Quadro 13).",
    "Todas as variáveis das hipóteses (etapa 4.1) estão no quadro.",
    "Todas as variáveis do quadro são usadas nos objetivos (etapa 3).",
])

# ================================================================ ETAPA 6
h1("Etapa 6", "Delineamento da pesquisa")
entrega("AV2, aula 10.")

caixa_info("Orientação.", [
    "Informe o tipo de pesquisa e justifique a escolha. O delineamento orienta a definição da "
    "população, das fontes, do instrumento e da análise. Um delineamento inadequado compromete "
    "todas as etapas seguintes."])

h2("6.1", "Delineamento do projeto")

para("Marque um único delineamento principal.", after=6)

check([
    [("Pesquisa documental ou com dados secundários.", True),
     (" Usa base já existente, produzida por outra instituição (IBGE, BCB, CVM, ANP). É o "
      "delineamento mais comum na disciplina.", False)],
    [("Levantamento (survey).", True),
     (" Coleta dados primários por questionário. Exige a etapa 9 completa e os cuidados éticos da "
      "aula 7.", False)],
    [("Pesquisa ex-post-facto.", True),
     (" Compara grupos formados antes da pesquisa, sem manipulação pelo pesquisador.", False)],
    [("Estudo de caso com dados quantitativos.", True),
     (" Estuda uma organização com muitas medidas. O resultado não pode ser generalizado.", False)],
    [("Experimento ou quase-experimento.", True),
     (" Inclui sorteio ou designação de tratamento. Exige consulta prévia ao professor, pelo prazo "
      "necessário.", False)],
])

campo("JUSTIFICATIVA DO DELINEAMENTO", linhas=3,
      dica="relacione a escolha ao problema da etapa 1.3 e aos meios disponíveis")

h2("6.2", "Temporalidade")

check([
    [("Transversal.", True), (" Muitos casos em um único período.", False)],
    [("Longitudinal ou série temporal.", True),
     (" O mesmo objeto medido em vários períodos.", False)],
    [("Painel.", True), (" Muitos casos medidos em vários períodos.", False)],
])

campo("MOMENTO OU PERÍODO EXATO", linhas=2,
      dica="“dezembro de 2024”, “2018 a 2024, mensal”, “coortes de 2018 a 2021”")

h2("6.3", "Encadeamento das decisões")

para("Preencha a sequência para verificar a coerência entre as decisões. Uma célula incompatível "
     "com a anterior indica que o projeto precisa de revisão.", after=6)

tabela(
    ["O problema define…", "que define…", "que define…", "que define…"],
    [["o delineamento", "a população e as fontes", "o instrumento ou a extração",
      "a análise prevista"],
     ["", "", "", ""]],
    [4, 4, 4, 4], legenda="Quadro 15. Encadeamento das decisões")

# ================================================================ ETAPA 7
h1("Etapa 7", "Fonte de dados")
entrega("AV1 (preliminar) e AV2 (completa). A célula de carga deve funcionar na AV1.")

caixa_info("Orientação.", [
    "Identifique a base e avalie a fonte pelos seis critérios da aula 4. O critério principal é a "
    "capacidade de ", ("responder ao problema de pesquisa", True),
    ". Preencha esta etapa com o notebook aberto, a partir das saídas das células."])

h2("7.1", "Identificação da base")

tabela(
    ["Campo", "Preencha"],
    [["Nome da base", ""],
     ["Produtor (órgão ou instituição)", ""],
     ["Tabela, série ou código", ""],
     ["Endereço (URL ou endpoint da API)", ""],
     ["Forma de acesso (API, CSV aberto, download manual)", ""],
     ["Período coberto pela base", ""],
     ["Período usado no projeto", ""],
     ["Granularidade (empresa, município, UF, país)", ""],
     ["Número de observações carregadas (n)", ""],
     ["Número de colunas usadas", ""],
     ["Separador e codificação do arquivo", ""],
     ["Data de acesso", ""],
     ["Citação completa para o relatório", ""]],
    [6.5, 9.5], legenda="Quadro 16. Identificação da fonte")

h2("7.2", "Seis critérios de escolha da fonte")

tabela(
    ["#", "Critério", "Pergunta de avaliação", "Resposta"],
    [["1", "Periodicidade", "Qual é a frequência de atualização? Ela atende ao período do "
      "projeto?", ""],
     ["2", "Granularidade", "A observação é a empresa, o município, a UF ou o país?", ""],
     ["3", "Cobertura", "Quais territórios e anos estão disponíveis?", ""],
     ["4", "Metadado", "Quem produz a base, com que metodologia e com que política de revisão?", ""],
     ["5", "Licença e citação", "Que uso é permitido? Como a fonte deve ser citada?", ""],
     ["6", "Acesso", "O acesso é por API, por arquivo ou por digitação?", ""]],
    [0.7, 3.0, 6.5, 5.8], legenda="Quadro 17. Avaliação da fonte pelos seis critérios")

caixa_info("Critérios com maior frequência de problemas.", [
    ("Cobertura.", True),
    (" A base pode conter a variável desejada para outro período ou outro território. ",
     False),
    ("Metadado.", True),
    (" Sem metadados, não é possível saber se a série foi recalculada, se houve mudança de "
     "metodologia ou se o número é preliminar. Um número sem origem conhecida não deve ser usado "
     "no relatório.", False)])

h2("7.3", "Quatro defeitos de qualidade dos dados")

para("Verifique os quatro defeitos na base antes da análise. Para cada um, informe o número de "
     "casos e o tratamento adotado. Valores ausentes devem ser contados e declarados, sem "
     "preenchimento por estimativa pessoal.", after=6)

tabela(
    ["Defeito", "Ocorrência nas bases da disciplina", "Número de casos na base", "Tratamento adotado"],
    [["Coluna ou célula vazia",
      "A coluna “Valor de Compra” da ANP está vazia nas 12 planilhas. Na CVM, 35 de 451 "
      "companhias não têm setor", "", ""],
     ["Escalas e unidades diferentes",
      "Na CVM, 444 companhias declaram em MIL e 7 em UNIDADE. Sem conversão, a mediana das "
      "segundas parece 34 vezes maior. O programa não emite aviso sobre esse defeito", "", ""],
     ["Número no padrão nacional",
      "O preço “6,29” e a data DD/MM/AAAA da ANP exigem o parâmetro decimal=\",\". Sem ele, a "
      "coluna é lida como texto e o cálculo falha ou resulta em erro", "", ""],
     ["Codificação",
      "A CVM publica em latin-1. A leitura com outra codificação altera os acentos e pode "
      "produzir resultado incorreto sem aviso", "", ""]],
    [3.0, 6.5, 3.0, 3.5], legenda="Quadro 18. Quatro defeitos de qualidade dos dados")

h2("7.4", "Ética dos dados")

caixa_info("Orientação.", [
    "O uso de dados secundários também exige cuidado ético. O risco principal é a ",
    ("reidentificação", True),
    ", que ocorre quando o cruzamento de duas bases agregadas permite identificar uma empresa ou "
    "uma pessoa. A reidentificação viola o sigilo mesmo quando cada base, isolada, o preserva. Em "
    "projetos com dados primários, os itens de coleta primária são obrigatórios."])

check([
    "A base é pública, e a licença permite o uso em pesquisa.",
    "Todas as células publicadas respeitam o número mínimo de casos definido pela fonte.",
    "O cruzamento de bases não permite identificar uma empresa ou pessoa específica.",
    "A fonte é citada na forma exigida, em todas as tabelas e figuras.",
    [("Coleta primária:", True),
     (" o instrumento informa objetivo, uso dos dados, voluntariedade e contato do "
      "responsável.", False)],
    [("Coleta primária:", True),
     (" há consentimento livre e esclarecido, conforme a Res. CNS 466/2012.", False)],
    [("Coleta primária:", True),
     (" os dados de identificação são guardados em separado das respostas.", False)],
])

campo("RISCOS ÉTICOS DO PROJETO E MEDIDAS ADOTADAS", linhas=3)

h2("7.5", "Verificação da carga da base")

caixa_info("Exigência da AV1.", [
    "A célula que carrega a base deve ser executada diante do professor, do início ao fim, sem "
    "erro. Registre abaixo os dados da célula e o resultado impresso."])

tabela(
    ["Item", "Preencha"],
    [["Link do notebook no Colab", ""],
     ["Nome da célula ou seção que carrega a base", ""],
     ["Linhas e colunas informadas pelo shape", ""],
     ["Primeiro número verificado para confirmar a carga", ""],
     ["Célula de contingência em caso de falha da API (arquivo em dados/)", ""]],
    [7, 9], legenda="Quadro 19. Carga da base")

# ================================================================ ETAPA 8
h1("Etapa 8", "População, amostra e amostragem")
entrega("AV2, aula 10, com o relatório de sorteio.")

caixa_info("Orientação.", [
    "Informe todos os casos de interesse (a população), os casos que entram na análise (a amostra "
    "ou o censo) e a forma de seleção. O uso de uma base oficial completa costuma corresponder a um ",
    ("censo da base", True),
    ". Nesse caso, o sorteio é dispensado, mas o projeto deve declarar que a base é a população "
    "inteira e indicar as conclusões permitidas."])

h2("8.1", "População e unidade de observação")

tabela(
    ["Campo", "Preencha", "Exemplo"],
    [["Unidade de observação", "", "Um posto revendedor"],
     ["População-alvo, por extenso", "", "Postos de gasolina do Maranhão em 2025"],
     ["Tamanho da população (N), se conhecido", "", "Não publicado pela ANP"],
     ["Cadastro usado como moldura amostral", "", "Pesquisa SHPC da ANP"],
     ["Casos ausentes da moldura, com o motivo", "", "Postos não pesquisados pela ANP"]],
    [5.5, 5.5, 5.0], legenda="Quadro 20. População e unidade de observação")

h2("8.2", "Censo ou amostra")

check([
    [("Censo da base.", True),
     (" O projeto usa todos os casos da base. Os números descrevem a base e não são estimativas de "
      "uma população maior.", False)],
    [("Amostra probabilística.", True),
     (" Os casos foram sorteados, o que permite calcular a margem de erro e o intervalo de "
      "confiança.",
      False)],
    [("Amostra não probabilística.", True),
     (" Os casos não foram sorteados. O relatório declara que o resultado não pode ser "
      "generalizado e que a margem de erro não se aplica.", False)],
])

h2("8.3", "Técnica de amostragem")

tabela(
    ["Grupo", "Técnica", "Condição de uso", "☐"],
    [["Probabilística", "Aleatória simples",
      "Cadastro completo e casos homogêneos", ""],
     ["Probabilística", "Sistemática",
      "Cadastro ordenado, sem periodicidade que coincida com o intervalo de seleção", ""],
     ["Probabilística", "Estratificada",
      "Subgrupos internamente homogêneos e diferentes entre si (setor, porte, região)", ""],
     ["Probabilística", "Por conglomerados",
      "Casos agrupados naturalmente (municípios, escolas, filiais)", ""],
     ["Não probabilística", "Por conveniência",
      "Casos acessíveis ao pesquisador. O resultado não pode ser generalizado", ""],
     ["Não probabilística", "Por cotas",
      "Proporções conhecidas da população, sem sorteio dentro da cota", ""],
     ["Não probabilística", "Intencional ou por julgamento",
      "Casos escolhidos por serem típicos ou extremos", ""],
     ["Não probabilística", "Bola de neve",
      "Indicação de novos participantes pelos respondentes, em populações de difícil acesso", ""]],
    [3.0, 3.2, 8.0, 0.8], legenda="Quadro 21. Técnicas de amostragem")

campo("TÉCNICA ADOTADA E JUSTIFICATIVA", linhas=3,
      dica="em caso de sorteio, informe a semente e a célula do notebook")

h2("8.4", "Tamanho da amostra")

caixa_info("Orientação.", [
    "O tamanho da amostra depende da margem de erro e do nível de confiança. Declare os dois "
    "valores, use a célula de cálculo da aula 9 e registre o resultado. O tamanho adotado em outro "
    "trabalho não serve de referência, porque corresponde a outra margem e a outra população."])

tabela(
    ["Parâmetro", "Símbolo", "Valor adotado", "Origem"],
    [["Nível de confiança", "1 − α", "", "Decisão do pesquisador, em geral 95%"],
     ["Valor crítico", "z ou t", "", "Saída da célula"],
     ["Margem de erro aceita", "e", "", "Decisão do pesquisador, na unidade da variável"],
     ["Proporção esperada (se a variável é proporção)", "p", "", "Estudo anterior, ou 0,5"],
     ["Desvio padrão esperado (se é média)", "s", "", "Pesquisa-piloto ou literatura"],
     ["Tamanho da população, se finita", "N", "", "Quadro 20"],
     ["Tamanho da amostra calculado", "n", "", "Saída da célula da aula 9"],
     ["Tamanho efetivamente obtido", "n obtido", "", "Contagem no notebook"],
     ["Perda ou não resposta", "n − n obtido", "", "Diferença entre os dois tamanhos, com o motivo"]],
    [6.0, 2.0, 3.5, 4.5], legenda="Quadro 22. Parâmetros do tamanho da amostra")

campo("FRASE SOBRE O TAMANHO DA AMOSTRA", linhas=3,
      dica="“Para uma margem de ____ e confiança de 95%, o cálculo indicou n = ____, e foram obtidos ____ casos.”")

h2("8.5", "Alcance da conclusão")

campo("GENERALIZAÇÃO POSSÍVEL", linhas=3,
      dica="o resultado se aplica à base, à população sorteada ou somente aos casos observados")

# ================================================================ ETAPA 9
h1("Etapa 9", "Instrumento de coleta (somente para dados primários)")
entrega("AV2, aula 10.")

caixa_info("Projetos com dados secundários.", [
    "Se o projeto usa base secundária, marque “não se aplica” em 9.1, apresente o motivo em uma "
    "linha e passe para a etapa 10."])

h2("9.1", "Aplicabilidade da etapa")

check([
    [("Não se aplica.", True),
     (" O projeto usa dados secundários, com a extração descrita na etapa 7.5.",
      False)],
    [("Aplica-se.", True), (" O projeto coleta dados primários e exige os itens 9.2 a 9.5.", False)],
])

h2("9.2", "Características do instrumento")

tabela(
    ["Campo", "Preencha"],
    [["Tipo de instrumento (questionário, formulário, roteiro estruturado)", ""],
     ["Forma de aplicação (presencial, online, telefone)", ""],
     ["Número de itens", ""],
     ["Tempo estimado de resposta", ""],
     ["Escala principal usada", ""],
     ["Autoria do instrumento (própria, adaptada ou validada por outro autor)", ""],
     ["Referência, se adaptado ou validado", ""]],
    [8, 8], legenda="Quadro 23. Características do instrumento")

h2("9.3", "Escalas")

tabela(
    ["Escala", "O que mede", "Nível de mensuração", "Cuidado principal"],
    [["Nominal (sim/não, categorias)", "Pertencimento a uma categoria", "Nominal",
      "Categorias exaustivas e mutuamente exclusivas"],
     ["Likert (1 a 5, 1 a 7)", "Grau de concordância", "Ordinal",
      "Número ímpar de pontos cria um ponto neutro. A decisão deve ser declarada"],
     ["Diferencial semântico", "Posição entre dois extremos", "Ordinal",
      "Os extremos devem ser opostos"],
     ["Numérica aberta", "Quantidade, valor, contagem", "Razão",
      "Unidade declarada no enunciado do item"]],
    [3.6, 3.6, 3.0, 5.8], legenda="Quadro 24. Escalas e nível de mensuração")

h2("9.4", "Matriz de itens, objetivos e variáveis")

tabela(
    ["Item nº", "Enunciado do item", "Objetivo específico correspondente", "Variável", "Escala"],
    [["", "", "", "", ""], ["", "", "", "", ""], ["", "", "", "", ""], ["", "", "", "", ""],
     ["", "", "", "", ""], ["", "", "", "", ""]],
    [1.5, 6.0, 3.5, 3.0, 2.0], legenda="Quadro 25. Correspondência entre itens e objetivos",
    fonte="Exclua o item sem objetivo correspondente. Inclua um item para cada objetivo sem "
          "pergunta no instrumento.")

h2("9.5", "Pré-teste")

tabela(
    ["Campo", "Preencha"],
    [["Número de participantes", ""],
     ["Data de aplicação", ""],
     ["Itens que geraram dúvida", ""],
     ["Alterações feitas depois do pré-teste", ""]],
    [6, 10], legenda="Quadro 26. Pré-teste")

# ================================================================ ETAPA 10
h1("Etapa 10", "Matriz de amarração")
entrega("AV1 (preliminar) e AV2 (versão final).")

caixa_info("Orientação.", [
    "A matriz verifica a ", ("coerência interna", True),
    " do projeto. Cada linha relaciona o problema, o objetivo específico, a hipótese, as variáveis "
    "com os seus níveis, a base e a técnica de análise. Um elemento ausente ou incompatível com os "
    "demais indica que o projeto precisa de correção antes da análise."])

h2("10.1", "Exemplo de matriz preenchida")

tabela(
    ["Problema", "Objetivo específico", "Hipótese", "Variáveis (nível)", "Base", "Técnica"],
    [["Empresas empregadoras de maior porte sobrevivem mais que as de menor porte?",
      "Comparar taxas de sobrevivência em 3 anos por faixa de pessoal",
      "Quanto maior a faixa, maior a taxa",
      "Faixa de pessoal (ordinal) e taxa de sobrevivência (razão)",
      "Demografia das Empresas, SIDRA 9949",
      "Comparação de grupos"]],
    [3.4, 3.0, 2.2, 3.2, 2.4, 1.8], legenda="Quadro 27. Matriz de amarração preenchida",
    fonte="Até a aula 10, a coluna “técnica” informa o tipo de análise, como comparação de "
          "grupos, associação entre variáveis ou descrição. Os testes específicos são incluídos "
          "depois das aulas 11 e 12.")

h2("10.2", "Matriz do projeto")

para("Use uma linha para cada objetivo específico e repita o problema em todas as linhas.", after=6)

tabela(
    ["Problema", "Objetivo específico", "Hipótese", "Variáveis (nível)", "Base", "Técnica"],
    [["", "", "", "", "", ""], ["", "", "", "", "", ""], ["", "", "", "", "", ""],
     ["", "", "", "", "", ""]],
    [3.4, 3.0, 2.2, 3.2, 2.4, 1.8], legenda="Quadro 28. Matriz de amarração do projeto")

h2("10.3", "Identificação de incoerências")

para("Verifique se a matriz apresenta alguma das quatro incoerências abaixo e registre a correção "
     "adotada.", after=6)

tabela(
    ["Incoerência", "Ocorrência na matriz", "Identificada?", "Correção adotada"],
    [["Objetivo sem hipótese", "Linha com objetivo preenchido e hipótese vazia, em um projeto "
      "que compara grupos", "", ""],
     ["Hipótese com variável ausente da base",
      "A coluna de variáveis cita um item que não está no Quadro 14", "", ""],
     ["Técnica incompatível com o nível de mensuração",
      "Média de variável nominal ou teste t com variável ordinal de 3 pontos", "", ""],
     ["Problema respondido parcialmente",
      "O conjunto das linhas não responde a todos os aspectos do problema", "", ""]],
    [3.6, 5.4, 3.0, 4.0], legenda="Quadro 29. Quatro incoerências da matriz")

# ================================================================ ETAPA 11
h1("Etapa 11", "Plano de análise")
entrega("AV3, aula 14, com preenchimento a partir da aula 10.")

caixa_info("Orientação.", [
    "Informe os cálculos previstos, a ordem e a justificativa. O plano é escrito ", ("antes", True),
    " da execução da análise, para que a escolha do teste não dependa do resultado. Cada linha do "
    "plano corresponde a uma célula do notebook."])

h2("11.1", "Análise descritiva")

tabela(
    ["Variável", "Nível", "Medida de tendência central", "Medida de dispersão", "Forma", "Justificativa"],
    [["", "", "", "", "", ""], ["", "", "", "", "", ""], ["", "", "", "", "", ""],
     ["", "", "", "", "", ""], ["", "", "", "", "", ""]],
    [3.2, 1.6, 2.8, 2.8, 2.0, 3.6], legenda="Quadro 30. Plano da análise descritiva",
    fonte="Em distribuições assimétricas, a mediana representa melhor o caso típico (aula 5). Para "
          "comparar a dispersão de variáveis com unidades diferentes, use o coeficiente de "
          "variação.")

h2("11.2", "Figura prevista")

tabela(
    ["Campo", "Preencha"],
    [["Tipo de gráfico", ""],
     ["Variável do eixo x", ""],
     ["Variável do eixo y", ""],
     ["Justificativa do tipo de gráfico", ""],
     ["Resultado esperado na figura, se a hipótese for correta", ""]],
    [6, 10], legenda="Quadro 31. Figura 1 planejada")

h2("11.3", "Inferência")

caixa_info("Critérios de escolha do teste.", [
    "A escolha segue o mapa da aula 12 e depende do nível de mensuração da variável resposta, do "
    "número de grupos e dos pressupostos do teste paramétrico. Quando os pressupostos não são "
    "atendidos, usa-se o teste não paramétrico correspondente."])

tabela(
    ["Comparação", "Resposta", "Grupos", "Teste paramétrico", "Teste não paramétrico"],
    [["Uma média contra um valor de referência", "Numérica", "1", "Teste t de uma amostra",
      "Wilcoxon de uma amostra"],
     ["Duas médias independentes", "Numérica", "2", "Teste t de duas amostras (Welch)",
      "Mann-Whitney"],
     ["Duas medidas no mesmo caso", "Numérica", "2 pareados", "Teste t pareado",
      "Wilcoxon pareado"],
     ["Três ou mais médias", "Numérica", "3+", "ANOVA de um fator", "Kruskal-Wallis"],
     ["Duas variáveis categóricas", "Categórica", "Não se aplica", "Qui-quadrado de independência", "Não se aplica"],
     ["Distribuição observada contra esperada", "Categórica", "Não se aplica",
      "Qui-quadrado de aderência", "Não se aplica"],
     ["Associação entre duas numéricas", "Numérica", "Não se aplica", "Correlação de Pearson",
      "Correlação de Spearman"]],
    [3.7, 2.4, 2.1, 4.0, 3.8], legenda="Quadro 32. Escolha do teste")

tabela(
    ["Hipótese", "Teste escolhido", "Pressupostos verificados", "α", "Célula do notebook"],
    [["H1", "", "", "", ""], ["H2", "", "", "", ""], ["H3", "", "", "", ""]],
    [2.3, 3.5, 5.0, 1.0, 4.2], legenda="Quadro 33. Testes do projeto")

h2("11.4", "Modelo de regressão")

caixa_info("Condição de uso.", [
    "O modelo é adequado quando a pergunta trata do efeito de uma variável com as ",
    ("demais mantidas constantes", True),
    ". Usa-se a regressão linear quando a resposta é numérica e a regressão logística quando a "
    "resposta tem dois valores (0 ou 1). O relatório apresenta a tabela de cinco colunas da etapa "
    "12.4, sem a saída completa do programa."])

tabela(
    ["Campo", "Preencha"],
    [["Tipo de modelo (linear simples, linear múltipla, logística)", ""],
     ["Variável resposta", ""],
     ["Variáveis explicativas", ""],
     ["Variáveis de controle, se houver", ""],
     ["Variável de evento 0/1, se logística", ""],
     ["Resultado esperado para o coeficiente principal", ""]],
    [7, 9], legenda="Quadro 34. Modelo planejado")

h2("11.5", "Verificação do plano")

check([
    "Cada objetivo específico (etapa 3.3) tem pelo menos uma linha correspondente no plano.",
    "Cada teste do Quadro 33 foi escolhido pelos critérios do Quadro 32, com justificativa.",
    "Todas as estatísticas previstas são adequadas ao nível da variável (Quadro 13).",
    "O nível de significância foi declarado antes do cálculo do valor-p.",
    "Cada linha do plano tem uma célula correspondente no notebook.",
])

# ================================================================ ETAPA 12
h1("Etapa 12", "Resultados")
entrega("AV3, aula 14. Etapa com o maior peso na nota do relatório.")

caixa_info("Orientação.", [
    "Apresente os resultados em quatro elementos, na ordem do Quadro 35. Cada elemento é "
    "acompanhado de uma frase de interpretação, e ",
    ("cada número tem origem em uma célula executada", True),
    " do notebook. Tabelas e figuras têm número, título, unidade, n e fonte e são citadas no "
    "texto."])

h2("12.1", "Quatro elementos dos resultados")

tabela(
    ["Elemento", "Conteúdo", "Exemplo"],
    [["Tabela 1", "Número de casos, valor típico e dispersão",
      "236 postos, com média de R$ 5,97 (Ilha R$ 5,70 e interior R$ 6,31)"],
     ["Figura 1", "Forma da distribuição em cada grupo",
      "Boxplot por região, com caixas sem sobreposição"],
     ["Inferência", "Conclusão permitida pela amostra",
      "Diferença de R$ 0,61 (t = −19,44 e p < 0,001)"],
     ["Modelo", "Efeito de cada variável, com as demais constantes",
      "Bandeira de rede: + R$ 0,05 (p = 0,079). Ilha: − R$ 0,61. R² = 0,66"]],
    [2.2, 5.0, 8.8], legenda="Quadro 35. Quatro elementos dos resultados")

h2("12.2", "Elementos da frase completa")

caixa_info("Critério de avaliação.", [
    "Toda frase de resultado contém os quatro elementos do Quadro 36. ",
    ("O número sem frase recebe menos da metade da pontuação", True),
    ", e o uso de verbo causal com dados observacionais anula os pontos do modelo."])

tabela(
    ["#", "Elemento", "Conteúdo da frase"],
    [["1", "Tamanho do resultado", "O número, com a unidade"],
     ["2", "Casos", "O n, o recorte e o período"],
     ["3", "Incerteza", "O intervalo de confiança, o erro padrão ou o valor-p"],
     ["4", "Limite da conclusão", "A causa, a generalização ou os fatores não medidos"]],
    [0.8, 4.0, 11.2], legenda="Quadro 36. Elementos da frase completa")

caixa_exemplo([
    "“O preço médio da gasolina é R$ 0,61 por litro maior no interior que na Ilha de São Luís "
    "(236 postos pesquisados pela ANP no Maranhão em 2025). Os intervalos de 95% não se "
    "sobrepõem (de R$ 5,68 a R$ 5,72 na Ilha e de R$ 6,25 a R$ 6,37 no interior), e o teste t de Welch "
    "rejeita a igualdade (t = −19,44 e p < 0,001). Os dados não separam os efeitos do frete, da "
    "concorrência e da escala e não permitem identificar a causa da diferença.”"])

h2("12.3", "Tabela 1 e Figura 1")

campo("TÍTULO DA TABELA 1", linhas=1,
      dica="com a unidade, o n e o período")

tabela(
    ["Variável ou grupo", "n", "Média", "Mediana", "Desvio padrão", "Mínimo", "Máximo"],
    [["", "", "", "", "", "", ""], ["", "", "", "", "", "", ""], ["", "", "", "", "", "", ""],
     ["", "", "", "", "", "", ""]],
    [4.0, 1.4, 2.2, 2.2, 2.4, 1.9, 1.9], legenda="Quadro 37. Tabela 1 do projeto",
    fonte="Fonte: ____________ . Elaboração própria.")

campo("FRASE DE INTERPRETAÇÃO DA TABELA 1", linhas=3,
      dica="com os quatro elementos do Quadro 36")

campo("TÍTULO E DESCRIÇÃO DA FIGURA 1", linhas=3,
      dica="descreva em palavras. O gráfico é incluído no notebook e no relatório")

campo("FRASE DE INTERPRETAÇÃO DA FIGURA 1", linhas=3)

h2("12.4", "Inferência e modelo")

tabela(
    ["Hipótese", "Teste aplicado", "Estatística", "Valor-p", "Decisão sobre H₀"],
    [["H1", "", "", "", ""], ["H2", "", "", "", ""], ["H3", "", "", "", ""]],
    [2.3, 4.2, 2.9, 2.3, 4.3], legenda="Quadro 38. Resultado dos testes")

campo("FRASE DE INTERPRETAÇÃO DO TESTE", linhas=3)

para("A tabela do modelo tem sempre cinco colunas. A coluna “efeito” descreve em palavras o "
     "significado de cada linha.", after=6)

tabela(
    ["variável", "estimativa", "erro padrão", "valor-p", "efeito, em palavras"],
    [["intercepto (ex.)", "6,2901", "0,0252", "< 0,001", "preço previsto para bandeira branca no interior"],
     ["", "", "", "", ""], ["", "", "", "", ""], ["", "", "", "", ""], ["", "", "", "", ""]],
    [3.2, 2.4, 2.4, 2.0, 6.0], legenda="Quadro 39. Modelo em cinco colunas",
    fonte="Informe também o R² (ou o pseudo-R², na regressão logística) e o n do modelo. "
          "R² = ______     n = ______")

campo("FRASE DE INTERPRETAÇÃO DO MODELO", linhas=3,
      dica="uma frase para cada variável relevante, sem verbo causal")

h2("12.5", "Verificação dos resultados")

check([
    "Os quatro elementos estão presentes, na ordem do Quadro 35.",
    "Cada tabela e cada figura tem número, título, unidade, n e fonte.",
    "Todas as tabelas e figuras são citadas no texto.",
    "Cada elemento tem uma frase de interpretação, completa conforme o Quadro 36.",
    "Todos os números do relatório têm origem em uma célula executada.",
    "As frases sobre dados observacionais não usam “causa”, “provoca” ou “faz aumentar”.",
])

# ================================================================ ETAPA 13
h1("Etapa 13", "Discussão, limitações e implicações")
entrega("AV3, aula 14.")

caixa_info("Orientação.", [
    "Responda em uma frase ao problema da etapa 1.3, compare o resultado com a literatura da etapa "
    "2, declare as limitações e indique a implicação para a gestão. Na apresentação, o professor "
    "costuma perguntar ", ("que conclusões o resultado não permite", True),
    ". A etapa 13.4 prepara essa resposta."])

h2("13.1", "Resposta ao problema de pesquisa")

campo("RESPOSTA EM UMA FRASE", linhas=3,
      dica="retome o problema da etapa 1.3 e responda com o número principal")

h2("13.2", "Comparação com a literatura")

tabela(
    ["Referência", "Resultado da obra", "Resultado do projeto", "Convergência ou divergência, com explicação"],
    [["", "", "", ""], ["", "", "", ""], ["", "", "", ""]],
    [3.0, 4.0, 4.0, 5.0], legenda="Quadro 40. Comparação do resultado com a literatura")

h2("13.3", "Limitações")

caixa_info("Orientação.", [
    "Limitação é a declaração precisa do que a pesquisa não alcança. Apresente pelo menos três, "
    "sendo uma ", ("da base", True),
    " (o que ela não mede), uma ", ("do delineamento", True),
    " (o que ele não permite concluir) e uma ", ("do recorte", True),
    " (os casos a que o resultado não se aplica)."])

campo("LIMITAÇÃO 1: BASE", linhas=2,
      dica="o que a base não mede, número de casos ausentes e defeitos do Quadro 18 sem correção")

campo("LIMITAÇÃO 2: DELINEAMENTO", linhas=2,
      dica="observacional, transversal, sem sorteio, variáveis de confusão não medidas")

campo("LIMITAÇÃO 3: RECORTE", linhas=2,
      dica="território, período e população a que o resultado não se aplica")

h2("13.4", "Conclusões que o resultado não permite")

campo("TRÊS CONCLUSÕES NÃO PERMITIDAS PELOS DADOS", linhas=3,
      dica="conclusões que um leitor poderia tirar do resultado e que os dados não sustentam")

caixa_info("Exemplo de variável de confusão.", [
    "A região e a bandeira dos postos não foram sorteadas. Se os postos do interior são também mais "
    "distantes da base de distribuição, o custo do frete afeta o preço sem estar no modelo. O frete "
    "é uma ", ("variável de confusão", True),
    ", e por isso a associação entre região e preço não comprova causa."])

h2("13.5", "Implicação para a gestão")

campo("DECISÃO DE GESTÃO ORIENTADA PELO RESULTADO", linhas=3,
      dica="uma decisão específica, com o responsável por ela")

# ================================================================ ETAPA 14
h1("Etapa 14", "Cronograma")
entrega("AV1, aula 6, com atualização nas versões seguintes.")

tabela(
    ["Aula", "Atividade do projeto", "Prazo", "Concluída?"],
    [["1 a 2", "Escolha do tema (etapa 0) e classificação das variáveis (etapa 5)", "", ""],
     ["3", "Redação do problema e dos objetivos (etapas 1 a 3)", "", ""],
     ["4", "Avaliação da fonte pelos seis critérios (etapa 7)", "", ""],
     ["5", "Redação das hipóteses e da matriz (etapas 4 e 10)", "", ""],
     ["6", "Entrega da AV1 com a carga em funcionamento e definição do delineamento (etapa 6)", "", ""],
     ["7", "Conclusão do instrumento, se houver (etapa 9)", "", ""],
     ["8 a 9", "Definição da população, da técnica e do tamanho da amostra (etapa 8)", "", ""],
     ["10", "Entrega da AV2 com a matriz final e redação da hipótese nula (etapa 4.5)", "", ""],
     ["11 a 12", "Escolha e execução dos testes (etapa 11.3)", "", ""],
     ["13", "Ajuste da reta de regressão e de outro modelo, se necessário (etapas 11.4 e 12.4)", "", ""],
     ["14", "Entrega do relatório e do notebook e apresentação (AV3)", "", ""],
     ["15", "Prova final", "", ""]],
    [2.0, 8.6, 2.6, 2.8], legenda="Quadro 41. Cronograma do projeto")

# ================================================================ ETAPA 15
h1("Etapa 15", "Referências")
entrega("Em todas as entregas.")

caixa_info("Orientação.", [
    "Liste as referências em ABNT, em ordem alfabética de sobrenome, somente com as obras citadas "
    "no texto. As bases de dados também são citadas, com o produtor, o nome da tabela ou série e a ",
    ("data de acesso", True), "."])

caixa_exemplo([
    "GIL, Antonio Carlos. Como elaborar projetos de pesquisa. 7. ed. Barueri: Atlas, 2022.",
    "",
    "INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA. Demografia das Empresas e "
    "Empreendedorismo: tabela 9949. Rio de Janeiro: IBGE, 2024. Disponível em: "
    "https://sidra.ibge.gov.br/tabela/9949. Acesso em: 14 out. 2026."])

campo("REFERÊNCIAS", linhas=14)

# ================================================================ ETAPA 16
h1("Etapa 16", "Registro de uso de inteligência artificial")
entrega("AV3, aula 14. A omissão é falta de integridade acadêmica.")

caixa_info("Regra da disciplina.", [
    ("A IA explica, o código calcula e o estudante confere e escreve.", True),
    (" O uso de assistente é permitido e incentivado, sobretudo para adaptar a análise à base do "
     "projeto. Todo uso deve ser registrado. O registro ", False),
    ("não reduz a nota", True),
    (". A omissão é falta de integridade acadêmica.", False)])

h2("16.1", "Três modos de uso")

tabela(
    ["Modo", "Uso", "Forma de verificação"],
    [["Pergunta", "Dúvida conceitual, com o cartão de contexto incluído no pedido",
      "A resposta cita um número presente no cartão"],
     ["Encomenda", "Troca de coluna, filtro ou agrupamento",
      "O número confere, a soma dos grupos é igual ao total e o gráfico corresponde ao pedido"],
     ["Interpretação", "Apoio à interpretação de uma saída do notebook",
      "A frase é do estudante, e cada número está em uma saída executada"]],
    [3.0, 5.6, 7.4], legenda="Quadro 42. Três modos de uso do assistente")

h2("16.2", "Registro do projeto")

check([("Não usei assistente de IA neste projeto.", True)])

tabela(
    ["#", "Modo", "Pedido enviado", "Verificação realizada", "Alteração feita na resposta"],
    [["1", "", "", "", ""], ["2", "", "", "", ""], ["3", "", "", "", ""],
     ["4", "", "", "", ""], ["5", "", "", "", ""]],
    [0.8, 1.8, 5.0, 4.4, 4.0], legenda="Quadro 43. Registro de uso de IA")

# ================================================================ ETAPA 17
h1("Etapa 17", "Apresentação de 3 a 5 minutos")
entrega("AV3, aula 14. Vale 25 pontos.")

caixa_info("Orientação.", [
    "Use um slide, ou dois quando o segundo for a Figura 1, com cinco blocos de cerca de um minuto. ",
    ("A fala apresenta o conteúdo, e o slide serve de apoio", True),
    ". Use números em tamanho legível e uma única figura, sem projetar a tabela completa do "
    "modelo."])

tabela(
    ["Bloco", "Conteúdo", "Exemplo", "Seu projeto"],
    [["1. Problema", "Problema de gestão, em uma frase",
      "“O preço varia com a bandeira ou com a região?”", ""],
     ["2. Dados", "Fonte, recorte, unidade e n", "“ANP, 2025, 236 postos do Maranhão”", ""],
     ["3. Resultado", "Número principal, com a frase completa",
      "“O litro custa R$ 0,61 a mais no interior e R$ 0,05 a mais nos postos de rede”", ""],
     ["4. Limite", "Conclusão que o resultado não permite",
      "“O resultado se aplica aos postos pesquisados e não identifica a causa”", ""],
     ["5. Decisão", "Implicação para a gestão",
      "“Na compra de combustível da frota, a região é o critério principal, e a bandeira, o secundário”", ""]],
    [2.4, 3.6, 5.0, 5.0], legenda="Quadro 44. Cinco blocos da apresentação")

caixa_info("Organização das apresentações.", [
    "A ordem é sorteada no início da aula. O professor avisa aos 3 minutos e encerra a "
    "apresentação aos 5. Cada apresentação termina com uma pergunta da turma ou do professor, "
    "respondida em até um minuto. Os demais estudantes registram o resultado e o limite de cada "
    "trabalho em uma linha."])

campo("PERGUNTA PROVÁVEL DA TURMA E RESPOSTA PREPARADA", linhas=3)

# ================================================================ ANEXO A
h1("Anexo A", "Lista de verificação final")

caixa_info("Orientação.", [
    "Percorra a lista com o arquivo aberto e confirme cada item no documento. ",
    ("A avaliação considera somente o conteúdo do arquivo entregue.",
     True),
    (" Depois do envio, abra o link compartilhado para confirmar o acesso.", False)])

h3("Projeto")
check([
    "Todos os campos estão preenchidos, e os que não se aplicam trazem “não se aplica” com o "
    "motivo.",
    "O problema (1.3) está em forma de pergunta e atende às seis regras (1.4).",
    "Todo termo ambíguo do problema tem definição operacional (1.5).",
    "Os objetivos usam verbos de pesquisa, e o geral corresponde ao problema (3).",
    "Cada hipótese tem direção, variáveis e um teste definido (4 e 11.3).",
    "Toda variável tem nível, unidade e coluna da base (5.2).",
    "A fonte foi avaliada pelos seis critérios e quanto aos quatro defeitos (7.2 e 7.3).",
    "A matriz de amarração não apresenta nenhuma das quatro incoerências (10.3).",
    "Os quatro elementos dos resultados estão presentes, com frase de interpretação (12).",
    "As três limitações e as conclusões não permitidas estão escritas (13).",
    "As referências estão em ABNT, e as bases são citadas com data de acesso (15).",
    "O registro de IA está preenchido ou marcado com “não usei” (16).",
])

h3("Notebook")
check([
    "A configuração indica a base do projeto, e a carga funciona.",
    "A opção Ambiente de execução → Reiniciar e executar tudo termina sem erro.",
    "A soma dos grupos é igual ao total de casos.",
    "Cada número deste documento aparece em uma saída salva do notebook.",
    "O link foi compartilhado com o professor, e o acesso foi confirmado.",
])

h3("Apresentação")
check([
    "A duração foi cronometrada em ensaio e está entre 3 e 5 minutos.",
    "O slide contém os cinco blocos. O segundo slide, se houver, contém a Figura 1.",
    "O número principal é apresentado com a frase completa.",
    "A resposta sobre as conclusões que o resultado não permite está preparada.",
])

# ================================================================ ANEXO B
h1("Anexo B", "Reprodutibilidade: configuração do notebook")

caixa_info("Orientação.", [
    "O notebook da AV3 traz um relatório completo sobre os postos da ANP. Substitua os ",
    ("sete valores", True),
    (" do bloco de configuração e execute todas as células para gerar as seções com a sua base. "
     "Registre abaixo os valores usados, para que outra pessoa possa reproduzir o resultado.", False)])

tabela(
    ["Parâmetro", "Definição", "Exemplo", "Valor do projeto"],
    [["ARQUIVO", "Base usada, com “exemplo” ou o nome do arquivo CSV", "\"exemplo\"", ""],
     ["SEPARADOR", "Separador de colunas, que pode ser vírgula ou ponto e vírgula", "\",\"", ""],
     ["MEDIDA", "Variável quantitativa que o problema procura explicar", "\"gasolina\"", ""],
     ["GRUPO", "Variável categórica com os grupos comparados", "\"regiao\"", ""],
     ["OUTRA", "Segunda variável quantitativa, para a reta, ou vazio se não houver", "\"etanol\"", ""],
     ["UNIDADE", "Unidade da medida", "\"R$ por litro\"", ""],
     ["FONTE", "Citação da fonte", "\"ANP (2025)\"", ""]],
    [2.8, 5.2, 4.0, 4.0], legenda="Quadro 45. Configuração do notebook do projeto")

caixa_info("Conferência com a base do projeto.", [
    "Nos notebooks das aulas, o sinal [ok] indica que o número coincide com um resultado conhecido. "
    "Na base do projeto não há resultado conhecido, e ", ("a conferência cabe ao estudante", True),
    ". Verifique o número de linhas lidas, o de linhas sem valor e o de casos no relatório. Se os "
    "números forem incompatíveis com a documentação da base, identifique o erro antes de "
    "redigir o texto."])

# ================================================================ ANEXO C
h1("Anexo C", "Critérios de avaliação do projeto")

para("Critérios da AV3 (aula 14). Os pontos de cada item estão entre parênteses.",
     after=6)

tabela(
    ["Componente", "Critérios", "Pontos"],
    [["Relatório",
      "Problema, método e níveis coerentes (10) · Tabela 1 e Figura 1 com n, unidade e fonte "
      "(10) · teste escolhido pelos critérios do Quadro 32 e interpretado corretamente (10) · "
      "modelo em cinco colunas, sem verbo causal (10) · limitações (5) · frases completas (5)", "50"],
     ["Notebook",
      "Execução completa sem erro (10) · configuração e carga da base do projeto (5) · "
      "conferências executadas (5) · registro de IA preenchido ou “não usei” (5)", "25"],
     ["Apresentação",
      "Duração entre 3 e 5 minutos (5) · cinco blocos (10) · número principal com a frase "
      "completa (5) · resposta a uma pergunta (5)", "25"]],
    [3.2, 10.8, 2.0], legenda="Quadro 46. Critérios de avaliação da AV3")

caixa_info("Condição para a pontuação integral.", [
    "O número correto é apresentado em uma frase com os quatro elementos do Quadro 36. ",
    ("O número sem frase recebe menos da metade da pontuação", True),
    (", e o uso de verbo causal com dados observacionais anula os pontos do modelo.", False)])

# ================================================================ ANEXO D
h1("Anexo D", "Glossário")

tabela(
    ["Termo", "Definição"],
    [["População", "Conjunto de todos os casos de interesse da pesquisa"],
     ["Amostra", "Parte observada da população"],
     ["Unidade de observação", "O que cada caso representa, como uma empresa, um posto, um município ou um mês"],
     ["Parâmetro", "Valor calculado na população, em geral desconhecido (μ, σ, π)"],
     ["Estimativa", "Valor calculado na amostra para representar o parâmetro (x̄, s, p)"],
     ["Variável", "Característica que varia entre os casos"],
     ["Nível de mensuração", "Classificação em nominal, ordinal, intervalar ou de razão, que define as "
      "medidas permitidas"],
     ["Definição operacional", "Definição que informa como o fenômeno é medido"],
     ["Hipótese", "Afirmação sobre a relação entre duas variáveis, enunciada antes da consulta ao "
      "resultado"],
     ["Hipótese nula (H₀)", "Hipótese de ausência de diferença ou de associação"],
     ["Nível de significância (α)", "Probabilidade máxima aceita de rejeitar H₀ quando ela é "
      "verdadeira, declarada antes do teste"],
     ["Valor-p", "Probabilidade de um resultado tão extremo quanto o observado, se H₀ for "
      "verdadeira"],
     ["Erro tipo I", "Rejeitar H₀ quando ela é verdadeira"],
     ["Erro tipo II", "Não rejeitar H₀ quando ela é falsa"],
     ["Margem de erro", "Distância máxima esperada entre a estimativa e o parâmetro, no nível de "
      "confiança declarado"],
     ["Intervalo de confiança", "Faixa entre a estimativa menos a margem de erro e a estimativa mais "
      "a margem de erro"],
     ["Erro padrão", "Desvio padrão da distribuição amostral da estimativa"],
     ["Coeficiente de variação", "Desvio padrão dividido pela média, em porcentagem, usado para "
      "comparar a dispersão de variáveis com unidades diferentes"],
     ["Correlação", "Medida da relação linear entre duas variáveis numéricas, sem indicação de causa"],
     ["R²", "Proporção da variação da resposta que acompanha o modelo, sem indicação de causa"],
     ["Razão de chances (odds ratio)", "Fator que multiplica a chance do evento quando a variável "
      "explicativa aumenta uma unidade, na regressão logística"],
     ["Variável de confusão", "Variável associada à explicativa e à resposta, que explica parte da "
      "associação observada"],
     ["Matriz de amarração", "Tabela que relaciona problema, objetivo, hipótese, variáveis, base e "
      "técnica de análise"]],
    [4.0, 12.0], legenda="Quadro 47. Glossário")

espaco(2)
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(2)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run(p, "Métodos e Técnicas de Pesquisa Quantitativa  ·  Administração (Bacharelado)  ·  UFMA",
    size=9, bold=True, color=VINHO, font=F_TIT)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run(p, "Prof. Dr. Tadeu Gomes Teixeira  ·  material didático de uso livre na disciplina",
    size=9, color=CINZA, font=F_TIT)

import sys

out = os.path.join(RAIZ, "Template_Projeto_Pesquisa_Quantitativa.docx")
if len(sys.argv) > 1:
    out = sys.argv[1]
doc.save(out)
print("salvo:", out)

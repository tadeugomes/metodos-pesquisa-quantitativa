"""Desenha em SVG as figuras de dados dos capítulos, a partir de dados/. As do capítulo 4 estão em figuras_dispersao.py.

Grava capitulos/_<slug>-fig-*.qmd. Uso: python ferramentas/figuras.py
"""
import math
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
DADOS, CAPITULOS = RAIZ / "dados", RAIZ / "capitulos"


def br(valor, casas=0):
    return f"{valor:,.{casas}f}".replace(",", "#").replace(".", ",").replace("#", ".").replace("-", "−")


def gravar(nome, corpo, altura, descricao, largura=1100):
    """No celular a figura rola para o lado, em vez de encolher até ficar ilegível."""
    s = (f'<div class="rolo" tabindex="0" role="region" aria-label="Gráfico"><svg viewBox="0 0 {largura} {altura}" role="img" '
         f'aria-label="{descricao}" style="width:100%;height:auto;display:block" fill="currentColor">')
    (CAPITULOS / f"_{nome}.qmd").write_text("```{=html}\n" + s + "\n" + "\n".join(corpo) + "\n</svg></div>\n```\n",
                                            encoding="utf-8", newline="\n")


def texto(x, y, frase, tam=22, cor=None, ancora="start", peso=400):
    pintura = f' fill="var(--{cor})"' if cor else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" text-anchor="{ancora}" font-weight="{peso}"{pintura}>{frase}</text>'


def linha(x1, y1, x2, y2, cor="linha", esp=3, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="var(--{cor})" stroke-width="{esp}" {extra}/>'


def ret(x, y, w, h, cor, extra='rx="4"'):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(0, w):.1f}" height="{max(0, h):.1f}" fill="var(--{cor})" {extra}/>'


def circulo(x, y, r, cor, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--{cor})" {extra}/>'


def barras(nome, itens, descricao, maximo=None, esq=330, passo=50, unidade="%", casas=1):
    """Barras horizontais: itens = [(rótulo, valor, cor, complemento)]."""
    maximo = maximo or max(i[1] for i in itens)
    corpo = []
    for k, (rotulo, valor, cor, extra) in enumerate(itens):
        y = 8 + k * passo
        w = valor / maximo * (1100 - esq - 210)
        corpo += [texto(esq - 14, y + passo * .58, rotulo, 23, ancora="end"), ret(esq, y + 4, w, passo - 14, cor),
                  texto(esq + w + 10, y + passo * .6, f"{br(valor, casas)}{unidade}{extra}", 23, cor, peso=700)]
    gravar(nome, corpo, 12 + passo * len(itens), descricao)


def main():
    import figuras_capitulos
    figuras_capitulos.main()


if __name__ == "__main__":
    main()

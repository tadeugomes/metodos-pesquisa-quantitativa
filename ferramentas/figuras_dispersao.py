"""Desenha as figuras de dados do capítulo de dispersão a partir de dados/.

Grava capitulos/_dispersao-fig-lojas.qmd e capitulos/_dispersao-fig-postos.qmd.
Uso: python ferramentas/figuras_dispersao.py
"""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
LARGURA, ESQ, DIR = 1100, 210, 1070


def br(valor, casas):
    return f"{valor:.{casas}f}".replace(".", ",")


def figura(faixas, minimo, maximo, marcas, casas, descricao, raio, passo, classe):
    """Uma régua por grupo: um ponto por caso, a média em verde e um desvio para cada lado em violeta.

    faixas: lista de (nome, valores). Pontos que cairiam no mesmo lugar são empilhados.
    """
    x = lambda v: ESQ + (v - minimo) / (maximo - minimo) * (DIR - ESQ)
    alto = 128
    altura = alto * len(faixas) + 40
    # no celular a figura rola para o lado, em vez de encolher até ficar ilegível
    s = ['<div style="overflow-x:auto" tabindex="0" role="region" aria-label="Gráfico">',
         f'<svg viewBox="0 0 {LARGURA} {altura}" role="img" aria-label="{descricao}" '
         'style="width:100%;min-width:620px;height:auto;display:block" fill="currentColor">']
    for i, (nome, valores) in enumerate(faixas):
        chao = alto * (i + 1) - 14
        media, desvio = valores.mean(), valores.std(ddof=0)
        s.append(f'<rect x="{x(media - desvio):.1f}" y="{chao - 104}" width="{x(media + desvio) - x(media - desvio):.1f}" '
                 f'height="104" rx="8" fill="var(--distancia)" opacity=".2"/>')
        s.append(f'<line x1="{ESQ}" x2="{DIR}" y1="{chao}" y2="{chao}" stroke="var(--linha)" stroke-width="3"/>')
        s.append(f'<line x1="{x(media):.1f}" x2="{x(media):.1f}" y1="{chao - 104}" y2="{chao}" stroke="var(--ok)" stroke-width="4"/>')
        s.append(f'<text x="0" y="{chao - 72}" font-size="27" font-weight="800">{nome}</text>')
        s.append(f'<text x="0" y="{chao - 42}" font-size="22" fill="var(--ok)" font-weight="700">'
                 f'média {br(media, casas)}</text>')
        s.append(f'<text x="0" y="{chao - 14}" font-size="22" fill="var(--distancia)" font-weight="700">'
                 f'desvio {br(desvio, casas)}</text>')
        pilha = {}
        for v in sorted(valores):
            casa = round((v - minimo) / classe)
            pilha[casa] = pilha.get(casa, 0) + 1
            s.append(f'<circle cx="{x(minimo + casa * classe):.1f}" cy="{chao - raio - 3 - (pilha[casa] - 1) * passo:.1f}" '
                     f'r="{raio}" fill="var(--maquina)"/>')
    for m in marcas:
        s.append(f'<text x="{x(m):.1f}" y="{altura - 14}" text-anchor="middle" font-size="22" '
                 f'fill="var(--fraco)">{br(m, 2 if casas == 2 else 0)}</text>')
    s.append("</svg></div>")
    return "```{=html}\n" + "\n".join(s) + "\n```\n"


def main():
    destino = RAIZ / "capitulos"
    lojas = pd.read_csv(RAIZ / "dados" / "rede_12_lojas.csv")
    faixas = [(r, lojas.loc[lojas["regiao"] == r, "faturamento_mil"]) for r in ("Capital", "Interior")]
    (destino / "_dispersao-fig-lojas.qmd").write_text(
        figura(faixas, 30, 170, range(40, 161, 20), 1,
               "Faturamento de cada loja, em mil reais, na Capital e no Interior. As da Capital estão mais espalhadas.",
               11, 23, 5), encoding="utf-8", newline="\n")

    postos = pd.read_csv(RAIZ / "dados" / "postos_gasolina_ma_2025.csv")
    faixas = [(nome, postos.loc[postos["municipio"] == m, "preco_medio"])
              for nome, m in (("São Luís", "SAO LUIS"), ("Imperatriz", "IMPERATRIZ"))]
    (destino / "_dispersao-fig-postos.qmd").write_text(
        figura(faixas, 5.3, 7.1, [5.4, 5.6, 5.8, 6.0, 6.2, 6.4, 6.6, 6.8, 7.0], 2,
               "Preço médio da gasolina em cada posto, em São Luís e em Imperatriz. Em Imperatriz os preços estão mais espalhados.",
               4.4, 9.2, 0.02), encoding="utf-8", newline="\n")
    print("figuras gravadas")


if __name__ == "__main__":
    main()

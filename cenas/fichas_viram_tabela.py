"""Cena: doze lojas caem na caixa do seu porte; contar as fichas de cada caixa é a tabela de frequência."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from plano import *

PORTE = ["pequena", "pequena", "média", "média", "grande", "grande"] + ["média"] * 6
ORDEM = ["pequena", "média", "grande"]
t = abrir(10.5)
CX = {"pequena": -4.8, "média": 0, "grande": 4.8}
BASE = -2.75
for nome, x in CX.items():
    caixa((3.2, 0.14, 0.5), (x, BASE, 0), "cinza", t, raio=0.03)
    for s in (-1, 1):
        caixa((0.14, 3.7, 0.5), (x + s * 1.6, BASE + 1.8, 0), "cinza", t, raio=0.03)
    rotulo(t, nome, x, BASE - 0.45, 0.45, "ciano")
n = dict.fromkeys(ORDEM, 0)
for i, p in enumerate(PORTE):
    a = (-6.3 + (i % 6) * 2.52, 3.75 - (i // 6) * 1.05, 0.2)
    k = n[p]
    n[p] += 1
    b = (CX[p] - 0.7 + (k % 2) * 1.4, BASE + 0.5 + (k // 2) * 0.86, 0.2)
    f = ficha(t, f"L{i + 1:02d}", a, "maquina", 1.25, 0.76, 0.42)
    sai = 1.6 + i * 0.4
    chave(f, sai, a)
    chave(f, sai + 0.45, (b[0], 1.55, 0.6))
    chave(f, sai + 0.8, b)
for p in ORDEM:
    visivel(rotulo(t, str(n[p]), CX[p], 1.75, 1.1, "pessoa"), 7.6)
legenda(t, "doze lojas, classificadas pelo porte", 0, 1.6)
legenda(t, "cada ficha vai para a caixa da sua categoria", 1.6, 7.6)
legenda(t, "a contagem das caixas forma a tabela de frequência", 7.6, None, "pessoa")
fim()

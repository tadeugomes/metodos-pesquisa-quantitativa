"""Cena: 30 dos 236 postos são sorteados; a média da amostra fica perto da média de todos, e muda a cada sorteio."""
import csv, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from plano import *

with open(os.path.join(os.path.dirname(__file__), "..", "dados", "postos_gasolina_ma_2025.csv"), encoding="utf-8") as f:
    PRECOS = [float(l["preco_medio"]) for l in csv.DictReader(f)]
MEDIA = sum(PRECOS) / len(PRECOS)
N = 30
t = abrir(13)
COLS, P = 18, 0.42
lugar = lambda i: (-7.35 + (i % COLS) * P, 2.75 - (i // COLS) * P, 0.1)
caixa((COLS * P + 0.3, 0.1, 0.4), (-3.78, 2.75 - 14 * P + 0.05, 0), "cinza", t, raio=0.02)
for x in (-7.75, 0.2):
    caixa((0.1, 14 * P + 0.3, 0.4), (x, 0.1, 0), "cinza", t, raio=0.02)
caixa((5.2, 0.1, 0.4), (4.75, -1.1, 0), "cinza", t, raio=0.02)
for x in (2.15, 7.35):
    caixa((0.1, 3.4, 0.4), (x, 0.55, 0), "cinza", t, raio=0.02)
bolas = [bolinha(t, 0.17, lugar(i), "maquina") for i in range(len(PRECOS))]
rotulo(t, "236 postos", -3.78, 3.7, 0.55, "maquina")
rotulo(t, f"média de todos: {br(MEDIA)}", -3.78, -3.35 + 0.05, 0.5, "ok")
visivel(rotulo(t, "30 sorteados", 4.75, 2.85, 0.55, "pessoa"), 1.5)
r = random.Random(35)
VEZES = [(1.5, 6.9), (7.2, 14)]
for vez, (de, ate) in enumerate(VEZES):
    quem = r.sample(range(len(PRECOS)), N)
    for k, i in enumerate(quem):
        a = lugar(i)
        b = (2.75 + (k % 8) * 0.57, -0.75 + (k // 8) * 0.57, 0.1)
        o = bolinha(t, 0.23, a, "pessoa")
        s = de + 0.2 + k * 0.05
        visivel(o, s, ate)
        chave(o, s, a)
        chave(o, s + 0.7, b)
    m = sum(PRECOS[i] for i in quem) / N
    print("sorteio", vez, round(m, 3))
    visivel(rotulo(t, f"média da amostra: {br(m)}", 4.75, -1.75, 0.5, "pessoa"), de + 2.6, ate)
legenda(t, "a população: todos os postos que interessam", 0, 1.5)
legenda(t, "o sorteio escolhe 30: é a amostra", 1.5, 4.1)
legenda(t, "a média da amostra chega perto, mas não é igual", 4.1, 7.2, "pessoa")
legenda(t, "outro sorteio, outra média", 7.2)
fim()

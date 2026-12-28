"""Cena: as molas ligam cada loja à reta; a reta gira até a posição em que os quadrados das molas somam o mínimo."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from plano import *

with open(os.path.join(os.path.dirname(__file__), "..", "dados", "rede_12_lojas.csv"), encoding="utf-8") as f:
    LOJAS = [(int(l["anuncios_mil"]), int(l["faturamento_mil"])) for l in csv.DictReader(f)]
mx, my = (sum(c) / len(LOJAS) for c in zip(*LOJAS))
B = sum((x - mx) * (y - my) for x, y in LOJAS) / sum((x - mx) ** 2 for x, _ in LOJAS)
# lojas com o mesmo par de valores ficam lado a lado
X, Y = (lambda x: (x - 5.8) * 1.28), (lambda y: (y - 95) / 24.0 + 0.2)
soma = lambda b: sum((y - (my + b * (x - mx))) ** 2 for x, y in LOJAS)
print("inclinação", B, "somas", soma(0), soma(B))
t = abrir(12.5)
caixa((12.6, 0.07, 0.2), (0.0, Y(24), 0), "cinza", t, raio=0)
caixa((0.07, 6.3, 0.2), (X(1) - 0.1, Y(98), 0), "cinza", t, raio=0)
for v in (2, 4, 6, 8, 10):
    rotulo(t, str(v), X(v), Y(24) - 0.35, 0.36)
for v in (40, 80, 120, 160):
    rotulo(t, str(v), X(1) - 0.7, Y(v), 0.36)
rotulo(t, "faturamento", X(1) + 0.9, 4.05, 0.4, "cinza")
rotulo(t, "anúncios", 6.9, Y(24) + 0.35, 0.4, "cinza")
vistos, pontos = {}, []
for x, y in LOJAS:
    k = vistos.get((x, y), 0)
    vistos[(x, y)] = k + 1
    px = X(x) + (0.3 * k if k else 0)
    bolinha(t, 0.19, (px, Y(y), 0.25), "maquina")
    pontos.append((x, y, px))
reta = caixa((12.4, 0.11, 0.12), (0, 0, 0.1), "pessoa", t, raio=0.02, brilho=0.3)
molas = [caixa((0.075, 1, 0.08), (0, 0, 0.05), "violeta", t, raio=0, brilho=0.3) for _ in pontos]
GIRA, PARA = 3.4, 8.2


def por(quando, b):
    x1, x2 = 1.2, 10.4
    y1, y2 = Y(my + b * (x1 - mx)), Y(my + b * (x2 - mx))
    reta.location = ((X(x1) + X(x2)) / 2, (y1 + y2) / 2, 0.1)
    reta.keyframe_insert("location", frame=seg(quando))
    chave(reta, quando, None, None, math.atan2(y2 - y1, X(x2) - X(x1)))
    for m, (x, y, px) in zip(molas, pontos):
        yr = Y(my + b * ((px / 1.28 + 5.8) - mx))
        chave(m, quando, (px, (yr + Y(y)) / 2, 0.05), (1, max(0.001, abs(yr - Y(y))), 1))


por(0, 0)
por(GIRA, 0)
PASSOS = 24
for i in range(1, PASSOS + 1):
    f = i / PASSOS
    por(GIRA + (PARA - GIRA) * f, B * f * f * (3 - 2 * f))
CAIXA = 1.35
for i in range(PASSOS + 1):
    f = i / PASSOS
    de = 0 if i == 0 else GIRA + (PARA - GIRA) * f
    ate = None if i == PASSOS else GIRA + (PARA - GIRA) * (i + 1) / PASSOS
    b = B * f * f * (3 - 2 * f)
    visivel(rotulo(t, f"soma dos quadrados: {soma(b):,.0f}".replace(",", "."), 2.4, -1.75, 0.46, "violeta"), de, ate)
legenda(t, "cada mola é a distância de uma loja até a reta", 0, GIRA, "violeta")
legenda(t, "a reta gira, e as distâncias diminuem", GIRA, PARA)
legenda(t, "nesta posição, a soma dos quadrados é a menor possível", PARA, None, "pessoa")
fim()

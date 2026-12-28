"""Cena: cada bola desvia ao acaso dez vezes; muitas bolas formam sempre o mesmo morro."""
import os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from plano import *

LINHAS, BOLAS = 10, 160
DX, DY, TOPO, BASE, R = 0.84, 0.37, 3.9, -3.3, 0.125
t = abrir(13)
r = random.Random(12)
for i in range(LINHAS):
    for j in range(i + 1):
        bolinha(t, 0.06, ((j - i / 2) * DX, TOPO - i * DY, 0), "cinza", 0.2)
for j in range(LINHAS + 2):
    caixa((0.05, 3.1, 0.3), ((j - (LINHAS + 1) / 2) * DX, BASE + 1.55, 0), "cinza", t, raio=0)
caixa(((LINHAS + 1) * DX, 0.08, 0.3), (0, BASE - 0.04, 0), "cinza", t, raio=0)
caixas = [0] * (LINHAS + 1)
for b in range(BOLAS):
    sai = 0.4 + (b * 0.32 if b < 8 else 8 * 0.32 + (b - 8) * 0.036)
    passo = 0.12
    o = bolinha(t, R, (0, TOPO + 0.9, 0.1), "maquina")
    visivel(o, sai)
    chave(o, sai, (0, TOPO + 0.9, 0.1))
    d = 0
    for i in range(LINHAS):
        chave(o, sai + 0.2 + i * passo, ((d - i / 2) * DX + r.uniform(-.03, .03), TOPO - i * DY + 0.17, 0.1))
        d += r.random() < .5
    k = caixas[d]
    caixas[d] += 1
    x = (d - LINHAS / 2) * DX + (k % 3 - 1) * 0.255
    chega = sai + 0.2 + LINHAS * passo
    chave(o, chega, ((d - LINHAS / 2) * DX, 0.0, 0.1))
    chave(o, chega + 0.3, (x, BASE + R + (k // 3) * 0.245, 0.1))
FIM = 10.4
desvio = math.sqrt(LINHAS) / 2 * DX
alto = max(caixas) / 3 * 0.245 + 0.2
curva = traco(t, [(x / 20, BASE + alto * math.exp(-(x / 20) ** 2 / 2 / desvio ** 2)) for x in range(-90, 91)], 0.06, "ok", 0.3)
curva.location.z = 0.35
visivel(curva, FIM)
legenda(t, "em cada pino, a bola vai para a esquerda ou para a direita", 0, 4.2)
legenda(t, "não é possível prever a posição de uma única bola", 4.2, 7)
legenda(t, "a distribuição de muitas bolas é previsível", 7, FIM)
legenda(t, "curva normal: simétrica e com um único pico", FIM, None, "ok")
fim()

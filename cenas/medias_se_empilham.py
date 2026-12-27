"""Cena: os preços se espalham muito; as médias de 30 postos se empilham perto do valor verdadeiro."""
import csv, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from plano import *

with open(os.path.join(os.path.dirname(__file__), "..", "dados", "postos_gasolina_ma_2025.csv"), encoding="utf-8") as f:
    PRECOS = [float(l["preco_medio"]) for l in csv.DictReader(f)]
MEDIA = sum(PRECOS) / len(PRECOS)
AMOSTRAS, N, FAIXA = 120, 30, 0.05
X = lambda v: (v - 6.2) / 0.9 * 7.4
t = abrir(12.5)
r = random.Random(3)
Y1, Y2 = 1.55, -2.95
for y in (Y1, Y2):
    caixa((15, 0.07, 0.3), (0, y - 0.05, 0), "cinza", t, raio=0.01)
    for v in (5.4, 5.7, 6.0, 6.3, 6.6, 6.9):
        rotulo(t, br(v, 2), X(v), y - 0.4, 0.34)
largura = X(FAIXA) - X(0)
pilha = {}
for p in PRECOS:
    i = int(p / FAIXA)
    k = pilha.get(i, 0)
    pilha[i] = k + 1
    caixa((largura - 0.05, 0.062, 0.2), (X((i + .5) * FAIXA), Y1 + 0.03 + k * 0.068, 0), "maquina", t, raio=0, brilho=0.1)
rotulo(t, "236 preços", 5.2, 3.6, 0.5, "maquina")
visivel(rotulo(t, "médias de 30 postos", 4.6, -0.6, 0.5, "pessoa"), 1.6)
caixa((0.07, 7.4, 0.1), (X(MEDIA), 0.4, -0.2), "ok", t, raio=0, brilho=0.4)
rotulo(t, f"média {br(MEDIA)}", X(MEDIA) + 1.45, 4.15, 0.42, "ok")
pilha = {}
H = 0.115
for a in range(AMOSTRAS):
    m = sum(r.sample(PRECOS, N)) / N
    i = int(m / FAIXA)
    k = pilha.get(i, 0)
    pilha[i] = k + 1
    s = 1.8 + (a * 0.45 if a < 6 else 6 * 0.45 + (a - 6) * 0.045)
    o = caixa((largura - 0.05, H - 0.02, 0.2), (X(m), Y1 - 0.8, 0.1), "pessoa", t, raio=0, brilho=0.1)
    visivel(o, s)
    chave(o, s, (X(m), Y1 - 0.8, 0.1))
    chave(o, s + 0.4, (X((i + .5) * FAIXA), Y2 + 0.06 + k * H, 0.1))
print(sorted(pilha.items()))
legenda(t, "os preços se espalham de 5,39 a 7,01", 0, 1.8, "maquina")
legenda(t, "sorteie 30 postos, tire a média e guarde. Repita", 1.8, 6)
legenda(t, "as médias caem perto do valor verdadeiro", 6, 9.8, "pessoa")
legenda(t, "a largura deste morro é o erro padrão", 9.8, None, "pessoa")
fim()

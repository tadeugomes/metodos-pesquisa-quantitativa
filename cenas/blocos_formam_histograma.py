"""Cena: cada loja é um bloco que cai na faixa do seu faturamento; as pilhas formam o histograma."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from plano import *

with open(os.path.join(os.path.dirname(__file__), "..", "dados", "rede_12_lojas.csv"), encoding="utf-8") as f:
    FAT = [int(l["faturamento_mil"]) for l in csv.DictReader(f)]
INICIO, FAIXA, N = 30, 20, 7
L, H, BASE = 1.85, 0.72, -2.7
X = lambda v: (v - INICIO) / FAIXA * L - N * L / 2
t = abrir(11)
caixa((N * L + 0.4, 0.08, 0.3), (0, BASE - 0.06, 0), "cinza", t, raio=0.02)
for i in range(N + 1):
    v = INICIO + i * FAIXA
    caixa((0.05, 0.25, 0.3), (X(v), BASE - 0.12, 0), "cinza", t, raio=0)
    rotulo(t, str(v), X(v), BASE - 0.52, 0.4)
pilha = [0] * N
for k, v in enumerate(FAT):
    i = (v - INICIO) // FAIXA
    x = X(INICIO + (i + .5) * FAIXA)
    f = ficha(t, str(v), (x, 5.4, 0.1), "maquina", L - 0.08, H - 0.06, 0.42)
    sai = 0.7 + k * 0.55
    chave(f, sai, (x, 5.4, 0.1))
    chave(f, sai + 0.55, (x, BASE + H / 2 + pilha[i] * H, 0.1))
    pilha[i] += 1
FIM = 0.7 + len(FAT) * 0.55 + 0.4
for i, n in enumerate(pilha):
    if n:
        visivel(rotulo(t, str(n), X(INICIO + (i + .5) * FAIXA), BASE + n * H + 0.4, 0.6, "pessoa"), FIM)
legenda(t, "cada bloco é uma loja e cai na faixa do seu faturamento", 0, FIM)
legenda(t, "a altura da pilha é o número de lojas na faixa", FIM, None, "pessoa")
fim()

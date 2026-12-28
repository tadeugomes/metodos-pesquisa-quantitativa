"""Cena: se a vitrine não importa, os rótulos podem ser trocados; embaralhar mostra a diferença que o acaso faz."""
import os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from plano import *

NOVA, ANTIGA = [8, 12, 9, 15, 11, 11], [5, 7, 3, 9, 6, 6]
VALORES = NOVA + ANTIGA
t = abrir(13.5)
X = lambda k: -4.55 + (k % 6) * 1.55
Y = lambda k: 2.3 if k < 6 else -0.3
rotulo(t, "nova", -6.7, 2.3, 0.55, "pessoa")
rotulo(t, "antiga", -6.7, -0.3, 0.55, "ciano")
for y in (2.3, -0.3):
    caixa((9.8, 1.75, 0.08), (-0.67, y, -0.3), "piso", t, raio=0.03)
cartas = [ficha(t, str(v), (X(k), Y(k), 0.1), "pessoa" if k < 6 else "maquina", 1.25, 1.35, 0.75) for k, v in enumerate(VALORES)]
media = lambda v: sum(v) / len(v)
r = random.Random(864)
ordem = list(range(12))
VEZES = [(3.2, "1º"), (6.6, "2º"), (10.0, "3º")]


def placar(ordem, de, ate, cor):
    a, b = media([VALORES[i] for i in ordem[:6]]), media([VALORES[i] for i in ordem[6:]])
    d = a - b
    visivel(rotulo(t, br(a, 1), 5.5, 2.3, 0.7), de, ate)
    visivel(rotulo(t, br(b, 1), 5.5, -0.3, 0.7), de, ate)
    visivel(rotulo(t, f"diferença: {'+' if d > 0 else ''}{br(d, 1).replace('-', '−')}", 0, -2.4, 0.75, cor), de, ate)
    print("diferença", round(d, 2))


rotulo(t, "média", 5.5, 3.7, 0.45, "cinza")
placar(ordem, 0.4, VEZES[0][0], "ok")
for i in range(12):
    chave(cartas[i], 0, (X(i), Y(i), 0.1))
for v, (de, _) in enumerate(VEZES):
    for k, i in enumerate(ordem):
        chave(cartas[i], de, (X(k), Y(k), 0.1), None, 0)
        chave(cartas[i], de + 0.7, (r.uniform(-1.6, 0.4), r.uniform(0.4, 1.6), 0.1 + 0.2 * i), None, r.uniform(-.8, .8))
    r.shuffle(ordem)
    for k, i in enumerate(ordem):
        chave(cartas[i], de + 1.0 + k * 0.04, None, None, None)
        chave(cartas[i], de + 1.7 + k * 0.04, (X(k), Y(k), 0.1), None, 0)
    ate = VEZES[v + 1][0] if v + 1 < len(VEZES) else None
    placar(ordem, de + 2.2, ate, "risco")
legenda(t, "vendas de doze lojas, com 5 a mais na vitrine nova", 0, VEZES[0][0])
legenda(t, "sem efeito da vitrine, as cartas podem ser redistribuídas", VEZES[0][0], VEZES[1][0])
legenda(t, "estas diferenças decorrem somente do acaso", VEZES[1][0], VEZES[2][0], "risco")
legenda(t, "em mil redistribuições, quantas diferenças chegam a 5?", VEZES[2][0] + 1.6, None, "ok")
fim()

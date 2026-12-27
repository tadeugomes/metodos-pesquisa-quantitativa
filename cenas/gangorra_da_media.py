"""Cena: a média é o ponto que equilibra os pesos; um peso distante puxa o ponto para longe do grupo."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from plano import *

GRUPO = [2.0, 2.0, 2.2, 2.5, 2.5, 2.6, 2.8, 3.4]  # os salários do capítulo, em mil reais
LONGE = 25
M1 = sum(GRUPO) / len(GRUPO)
M2 = (sum(GRUPO) + LONGE) / (len(GRUPO) + 1)
U = 0.5
X = lambda v: (v - 13) * U
Y = -0.9
t = abrir(12)
viga = vazio("viga")
viga.parent = t
caixa((25.5 * U + 0.9, 0.2, 0.7), (X(13), 0, 0), "folha", viga, raio=0.04)
for v in range(0, 26, 5):
    caixa((0.05, 0.3, 0.75), (X(v), 0, 0), "cinza", viga, raio=0)
# cada peso fica no lugar do seu salário; os que se cobririam sobem uma fileira
fileiras = []
for v in GRUPO:
    k = next((i for i, f in enumerate(fileiras) if X(v) - X(f[-1]) >= 0.45), len(fileiras))
    if k == len(fileiras):
        fileiras.append([])
    fileiras[k].append(v)
    bolinha(viga, 0.22, (X(v), 0.33 + 0.45 * k, 0.2), "maquina")
novo = esfera(0.34, (X(LONGE), 5.6, 0.2), "pessoa", viga, 0.15)
CHEGA, CAI, ANDA, PARA = 3.6, 4.4, 6.6, 8.4
chave(novo, CHEGA - 0.6, (X(LONGE), 5.6, 0.2))
chave(novo, CHEGA, (X(LONGE), 0.44, 0.2))


def pousar(quando, pivo, giro):
    """Gira a viga em torno do ponto de apoio."""
    px = X(pivo)
    chave(viga, quando, (px - px * math.cos(giro), Y - px * math.sin(giro), 0), None, giro)


QUEDA = -0.13
pousar(0, M1, 0)
pousar(CHEGA, M1, 0)
for i in range(1, 9):
    f = i / 8
    pousar(CHEGA + (CAI - CHEGA) * f, M1, QUEDA * f * f)
pousar(ANDA, M1, QUEDA)
for i in range(1, 25):
    f = i / 24
    s = f * f * (3 - 2 * f)
    pousar(ANDA + (PARA - ANDA) * f, M1 + (M2 - M1) * s, QUEDA * (1 - s))
apoio = vazio("apoio")
apoio.parent = t
from objetos import _malha
_malha("cunha", [(-.65, -1.15, -.3), (.65, -1.15, -.3), (0, -.12, -.3), (-.65, -1.15, .3), (.65, -1.15, .3), (0, -.12, .3)],
       [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], "ok", apoio, 0.1)
chave(apoio, 0, (X(M1), Y, 0))
chave(apoio, ANDA, (X(M1), Y, 0))
for i in range(1, 25):
    f = i / 24
    chave(apoio, ANDA + (PARA - ANDA) * f, (X(M1 + (M2 - M1) * f * f * (3 - 2 * f)), Y, 0))
for v in range(0, 26, 5):
    rotulo(t, str(v), X(v), -3.2 + 0.35, 0.42, "cinza")
visivel(rotulo(t, f"média {br(M1, 1)}", X(M1) + 0.2, -2.3 + 0.0, 0.5, "ok"), 0.8, ANDA)
visivel(rotulo(t, f"média {br(M2, 0)}", X(M2) + 0.2, -2.3, 0.5, "ok"), PARA)
legenda(t, "oito salários se equilibram no ponto 2,5", 0, CHEGA)
legenda(t, "chega um salário de 25 mil", CHEGA, ANDA, "pessoa")
legenda(t, "para equilibrar de novo, o apoio tem de andar até 5", ANDA, 9.4)
legenda(t, "ninguém ganha 5: a média saiu do meio do grupo", 9.4)
fim()

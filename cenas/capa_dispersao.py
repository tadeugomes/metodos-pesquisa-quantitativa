"""Capa: dois grupos presos ao mesmo centro, um espalhado e outro junto."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from objetos import *

cena = cenario_capa(1)
tela = vazio("tela")
tela.rotation_euler = (math.radians(58), 0, 0)
CENTRO, U = 3.0, 0.92


def grupo(notas, base, cor):
    for i, n in enumerate(notas):
        y = base - i * 0.42
        x = CENTRO + (n - 5) * U
        if n != 5:
            caixa((abs(n - 5) * U, 0.09, 0.09), ((CENTRO + x) / 2, y, 0), "violeta", tela, raio=0, brilho=0.35)
        esfera(0.3, (x, y, 0.15), cor, tela, brilho=0.12)


caixa((0.2, 8.4, 0.2), (CENTRO, 0, -0.1), "ok", tela, raio=0.05, brilho=0.35)
grupo([0, 10, 2, 8, 4, 6, 5, 5], 3.75, "maquina")
grupo([4, 6, 4.5, 5.5, 5, 5, 5, 5], -0.75, "ciano")
renderizar_capa(os.environ["SAIDA"])

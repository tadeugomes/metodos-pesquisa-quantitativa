"""Cena: cada nota se afasta da média; as distâncias viram quadrados; o lado do quadrado médio é a distância típica.

Tudo está na mesma escala (U por ponto de nota) e os números são calculados a partir das notas.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import *

NOTAS = [0, 2, 4, 5, 5, 6, 8, 10]
MEDIA = sum(NOTAS) / len(NOTAS)
VARIANCIA = sum((n - MEDIA) ** 2 for n in NOTAS) / len(NOTAS)
DESVIO = math.sqrt(VARIANCIA)
U = 0.7
br = lambda v, c=2: f"{v:.{c}f}".replace(".", ",")
X = lambda nota: (nota - MEDIA) * U

nova_cena(12.5)
tela = vazio("tela")
tela.rotation_euler = (math.radians(58), 0, 0)


def rotulo(frase, x, y, tamanho=0.45, cor="tinta", z=0.3, pai=None):
    o = texto(frase, (x, y, z), tamanho, cor, pai or tela)
    o.rotation_euler = (0, 0, 0)
    return o


def legenda(frase, de, ate=None, cor="tinta"):
    visivel(rotulo(frase, 0, -4.0, 0.56, cor), de, ate)


def chave(obj, quando, pos, escala):
    obj.location, obj.scale = pos, escala
    obj.keyframe_insert("location", frame=seg(quando))
    obj.keyframe_insert("scale", frame=seg(quando))


# régua das notas, com a média no centro
Y_REGUA = 1.25
caixa((10 * U + 0.5, 0.09, 0.09), (0, Y_REGUA, 0), "cinza", tela, raio=0.02)
for n in range(0, 11):
    caixa((0.05, 0.2, 0.09), (X(n), Y_REGUA, 0), "cinza", tela, raio=0)
    if n % 5 == 0:
        rotulo(str(n), X(n), Y_REGUA - 0.42, 0.42, "ok" if n == MEDIA else "tinta")
caixa((0.13, 2.75, 0.13), (0, Y_REGUA + 1.32, -0.1), "ok", tela, raio=0.03, brilho=0.3)
rotulo(f"média {br(MEDIA, 0)}", 0, 4.2, 0.5, "ok")

# cada par de notas fica numa altura, para os elásticos não se cobrirem
ALTURA = {0: 3.5, 10: 3.5, 2: 3.0, 8: 3.0, 4: 2.5, 6: 2.5}
SAIDA, CHEGADA = 1.4, 3.0
iguais = 0
for n in NOTAS:
    if n == MEDIA:
        esfera(0.22, (0, 1.56 + 0.45 * iguais, 0.25), "maquina", tela, brilho=0.1)
        iguais += 1
        continue
    y = ALTURA[n]
    bola = esfera(0.25, (0, y, 0.2), "maquina", tela, brilho=0.1)
    mover(bola, SAIDA, (0, y, 0.2))
    mover(bola, CHEGADA, (X(n), y, 0.2))
    d = abs(X(n))
    elastico = caixa((1, 0.11, 0.11), (0, y, 0.1), "violeta", tela, raio=0, brilho=0.3)
    chave(elastico, SAIDA, (0, y, 0.1), (0.001, 1, 1))
    chave(elastico, CHEGADA, (X(n) / 2, y, 0.1), (d, 1, 1))

legenda("oito notas de um treinamento", 0, SAIDA)
legenda("cada nota se afasta da média: umas pouco, outras muito", SAIDA, 4.6)

# cada distância vira um quadrado, na mesma escala da régua
fora = [n for n in NOTAS if n != MEDIA]
lados = [abs(X(n)) for n in fora]
VAO, BASE = 0.17, -3.3
esq = -(sum(lados) + VAO * (len(lados) - 1)) / 2
centro_y = BASE + max(lados) / 2
for k, (n, lado) in enumerate(zip(fora, lados)):
    t = 4.6 + 0.22 * k
    q = caixa((1, 1, 0.14), (0, 0, 0), "violeta", tela, raio=0)
    destino = (esq + lado / 2, BASE + lado / 2, 0)
    chave(q, t, (X(n) / 2, ALTURA[n], 0.1), (lado, 0.11, 1))
    chave(q, t + 1.0, destino, (lado, lado, 1))
    chave(q, 8.4, destino, (lado, lado, 1))
    chave(q, 9.4, (0, centro_y, 0), (DESVIO * U, DESVIO * U, 1))
    visivel(q, t, 9.4)
    numero = rotulo(br((n - MEDIA) ** 2, 0), destino[0], destino[1], 0.72 if lado > 1 else 0.42)
    visivel(numero, t + 1.0, 8.4)
    esq += lado + VAO

legenda("cada distância vira um quadrado", 4.6, 6.8, "violeta")
soma = sum((n - MEDIA) ** 2 for n in NOTAS)
legenda(f"somados: {br(soma, 0)}. Divididos pelas 8 notas: {br(VARIANCIA)}", 6.8, 9.4)

# o quadrado médio e o seu lado
L = DESVIO * U
medio = caixa((L, L, 0.14), (0, centro_y, 0), "violeta", tela, raio=0)
visivel(medio, 9.4)
visivel(rotulo(br(VARIANCIA), 0, centro_y, 0.7), 9.4)
lado = caixa((L, 0.16, 0.2), (0, centro_y + L / 2, 0.12), "folha", tela, raio=0, brilho=0.4)
mover(lado, 10.0, (0, centro_y + L / 2, 0.12))
mover(lado, 11.0, (L / 2, Y_REGUA, 0.3))
visivel(lado, 9.4)
visivel(rotulo(br(DESVIO), L / 2 + 0.05, Y_REGUA - 0.42, 0.5), 11.0)
legenda(f"o lado do quadrado médio é {br(DESVIO)}: uma distância típica", 9.4)

renderizar(os.environ["SAIDA"])

"""Capas dos capítulos, uma função por capa. O nome da capa chega pela variável CAPA.

Uso: python cenas/renderizar.py capas            (gera as que faltam)
"""
import math, os, random, sys
import bpy
sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from objetos import *

CX = 3.0  # centro da composição: o terço esquerdo é do título


def tela():
    t = vazio("tela")
    t.rotation_euler = (math.radians(58), 0, 0)
    return t


def bola(t, x, y, r, cor, z=0.1):
    return esfera(r, (x, y, z), cor, t, brilho=0.12)


def bloco(t, x, y, w, h, cor, z=0.0, prof=0.5, raio=0.08, brilho=0.1):
    return caixa((w, h, prof), (x, y, z), cor, t, raio=raio, brilho=brilho)


def o_que_e_pesquisa():
    grafico((CX - 1.6, 0.8, 0)).scale = (2.2, 2.2, 2.2)
    lupa((CX + 2.6, -1.8, 0)).scale = (2.6, 2.6, 2.6)
    pessoa((CX - 4.2, -2.0, 0)).scale = (1.5, 1.5, 1.5)


def porcentagem():
    t = tela()
    for x, lado, n in ((CX - 4.9, 2.0, 2), (CX - 1.5, 3.4, 2), (CX + 3.3, 5.2, 2)):
        for sx, sy, w, h in ((0, 1, lado, .16), (0, -1, lado, .16), (1, 0, .16, lado), (-1, 0, .16, lado)):
            bloco(t, x + sx * lado / 2, sy * lado / 2, w, h, "maquina", raio=0.03, prof=0.4)
        for i in range(n):
            bloco(t, x - .45 + i * .9, -lado / 2 + .55, .8, .8, "pessoa")


def variaveis():
    t = tela()
    r = random.Random(3)
    for k, (cor, n) in enumerate((("maquina", 3), ("pessoa", 6), ("violeta", 4))):
        x = CX - 3.6 + k * 3.6
        bloco(t, x, -2.9, 2.9, .25, "cinza")
        for s in (-1, 1):
            bloco(t, x + s * 1.35, -1.6, .2, 2.7, "cinza")
        for i in range(n):
            c = bloco(t, x - .6 + (i % 2) * 1.2, -2.45 + (i // 2) * .75, 1.05, .6, cor)
            c.rotation_euler = (0, 0, r.uniform(-.08, .08))
        c = bloco(t, x + r.uniform(-.4, .4), 1.5 + k * .8, 1.05, .6, cor)
        c.rotation_euler = (0, 0, r.uniform(-.6, .6))


def problema():
    t = tela()
    for i, (w, cor) in enumerate(((8.4, "maquina"), (6.0, "ciano"), (3.8, "violeta"), (1.7, "pessoa"))):
        bloco(t, CX, 2.9 - i * 1.55, w, 1.1, cor, prof=0.9)
    bola(t, CX, -3.2, .62, "ok")


def centro():
    t = tela()
    viga = bloco(t, CX, -.6, 11.4, .28, "folha", prof=0.8)
    prisma([(-.9, 0), (.9, 0), (0, 1.5)], .9, (0, 0, 0), "ok", None).location = (CX - 1.6, -1.35, -1.9)
    for i, x in enumerate((-5.0, -4.2, -4.2, -3.4, -3.4, -2.6, -2.6, -1.8)):
        bola(t, CX + x, .0 + (i % 2) * .8, .4, "maquina", .2)
    bola(t, CX + 5.0, .75, 1.15, "pessoa", .2)


def fontes():
    banco((CX - 2.6, 0, 0)).scale = (2.6, 2.6, 2.6)
    lupa((CX + 1.2, -1.6, 0)).scale = (2.2, 2.2, 2.2)
    escudo((CX + 4.6, -.4, 0)).scale = (1.9, 1.9, 1.9)


def projeto():
    t = tela()
    for i, cor in enumerate(("maquina", "ciano", "violeta", "pessoa", "risco")):
        solto = i == 4
        x, y = CX - 4.3 + i * 2.05 + (.75 if solto else 0), (-1.1 if solto else 0)
        b = bloco(t, x, y, 1.8, 1.8, cor, prof=0.8, raio=0.2)
        if solto:
            b.rotation_euler = (0, 0, -.35)
        if i < 4:
            bola(t, x + 1.0, y, .34, cor, .1)


def forma():
    t = tela()
    for i, n in enumerate((1, 3, 6, 4, 2, 3, 4, 2, 1)):
        for k in range(n):
            bloco(t, CX - 4.4 + i * 1.1, -3.2 + k * 1.05, 1.0, .95, "maquina" if i < 5 else "pessoa")


def delineamentos():
    for i, cor in enumerate(("cinza", "ciano", "violeta", "ok")):
        h = 0.7 + i * 1.05
        caixa((2.3, 2.3, h), (CX - 3.8 + i * 2.45, 0, h / 2), cor, raio=0.12, brilho=0.08)
        pessoa((CX - 3.8 + i * 2.45, 0, h))


def questionario():
    t = tela()
    bloco(t, CX - 1.4, 0, 5.2, 7.2, "folha", prof=0.2, raio=0.15)
    for i in range(4):
        y = 2.5 - i * 1.65
        bloco(t, CX - 1.9, y + .35, 3.4, .22, "cinza", .15, .1, .03)
        for k in range(5):
            bola(t, CX - 3.3 + k * .95, y - .3, .26, "pessoa" if k == (3, 1, 4, 2)[i] else "cinza", .25)
    for i, cor in enumerate(("maquina", "violeta", "ok")):
        b = bloco(t, CX + 3.6 + (i % 2) * .8, 2.2 - i * 2.1, 2.6, 1.3, cor, prof=.4, raio=.35)
        for k in (-1, 0, 1):
            bola(t, b.location.x + k * .6, b.location.y, .15, "folha", .4)


def acaso():
    t = tela()
    for i in range(6):
        for j in range(i + 1):
            bola(t, CX + (j - i / 2) * 1.2, 3.6 - i * .62, .11, "cinza")
    for i, n in enumerate((1, 3, 6, 8, 6, 3, 1)):
        for k in range(n):
            bola(t, CX + (i - 3) * 1.2, -3.7 + k * .47, .24, "maquina")
    for x, y in ((.2, 3.9), (-.9, 2.1), (1.4, 1.2)):
        bola(t, CX + x, y + .2, .24, "pessoa")


def amostra():
    t = tela()
    r = random.Random(4)
    quem = set(r.sample(range(90), 12))
    for i in range(90):
        x, y = CX - 5 + (i % 10) * .62, 2.6 - (i // 10) * .62
        bola(t, x, y, .26, "pessoa" if i in quem else "maquina")
    for k in range(12):
        bola(t, CX + 2.7 + (k % 4) * .85, .9 - (k // 4) * .85, .37, "pessoa")
    for s in (-1, 1):
        bloco(t, CX + 3.98 + s * 2.05, .2, .16, 3.2, "cinza", raio=.03)
    bloco(t, CX + 3.98, -1.4, 4.26, .16, "cinza", raio=.03)


def margem():
    t = tela()
    bloco(t, CX, 0, .14, 8.2, "ok", -.2, raio=.03, brilho=.3)
    for i, d in enumerate((-.6, .9, -.2, .4, 2.6, -1.0, .1, .7)):
        y = 3.5 - i
        cor = "risco" if abs(d) > 2 else "pessoa"
        bloco(t, CX + d, y, 4.2, .16, cor, raio=.05)
        for s in (-1, 1):
            bloco(t, CX + d + s * 2.1, y, .14, .5, cor, raio=.05)
        bola(t, CX + d, y, .27, cor)


def hipotese():
    t = tela()
    for i in range(9):
        c = bloco(t, CX - 3.6 + i * .95, -.6 + math.sin(i / 8 * math.pi) * 1.9, 1.9, 2.7, "maquina" if i % 2 else "pessoa", i * .12, .1, .12)
        c.rotation_euler = (0, 0, .6 - i * .15)


def comparar():
    t = tela()
    for cor, cx, ns in (("maquina", CX - 2.2, (1, 2, 4, 5, 3, 1)), ("pessoa", CX + 2.6, (1, 3, 5, 4, 2, 1))):
        for i, n in enumerate(ns):
            for k in range(n):
                bola(t, cx + (i - 2.5) * .62, -2.2 + k * .62, .28, cor)
    bloco(t, CX, -2.65, 11, .14, "cinza", raio=.03)
    bloco(t, CX + .1, 2.2, 4.8, .16, "risco", raio=.03, brilho=.3)
    for s in (-1, 1):
        bloco(t, CX + .1 + s * 2.4, 2.2, .16, .8, "risco", raio=.03, brilho=.3)


def categorias():
    t = tela()
    for i, linha in enumerate(((6, 2, 4), (3, 7, 4))):
        for j, n in enumerate(linha):
            x, y = CX - 3.4 + j * 3.4, 1.9 - i * 3.6
            bloco(t, x, y, 3.1, 3.2, "piso", -.4, .2, .15)
            for k in range(n):
                bola(t, x - .8 + (k % 3) * .8, y - .85 + (k // 3) * .8, .33, "maquina" if i == 0 else "pessoa")


def relacao():
    t = tela()
    a = .72
    reta = bloco(t, CX, 0, 11.2, .17, "pessoa", .1, .2, .05, .3)
    reta.rotation_euler = (0, 0, math.atan(a))
    for x, d in ((-4.2, .8), (-3.2, -.9), (-2.2, .5), (-1.1, -.6), (-.2, 1.2), (.9, -.9), (1.8, .6), (2.9, -.7), (3.9, .8)):
        bola(t, CX + x, a * x + d, .32, "maquina", .2)
        bloco(t, CX + x, a * x + d / 2, .11, abs(d), "violeta", .05, .1, .02, .3)


def comunicar():
    grafico((CX - 2.8, .4, 0)).scale = (1.9, 1.9, 1.9)
    contrato((CX + .8, 0, 0)).scale = (2.1, 2.1, 2.1)
    pessoa((CX + 4.0, -1.0, 0)).scale = (1.9, 1.9, 1.9)


def escolher_teste():
    t = tela()
    for (x1, y1), (x2, y2) in (((0, 3), (-3.2, .2)), ((0, 3), (3.2, .2)), ((-3.2, .2), (-4.7, -2.8)), ((-3.2, .2), (-1.7, -2.8)), ((3.2, .2), (1.7, -2.8)), ((3.2, .2), (4.7, -2.8))):
        tubo([(CX + x1, y1, 0), (CX + x2, y2, 0)], .08, "cinza", t)
    for x, y, r, cor in ((0, 3, .8, "pessoa"), (-3.2, .2, .7, "violeta"), (3.2, .2, .7, "violeta"), (-4.7, -2.8, .62, "maquina"), (-1.7, -2.8, .62, "ciano"), (1.7, -2.8, .62, "ok"), (4.7, -2.8, .62, "risco")):
        bola(t, CX + x, y, r, cor)


def varias_explicacoes():
    t = tela()
    for y, cor in ((2.4, "maquina"), (0, "pessoa"), (-2.4, "violeta")):
        bola(t, CX - 4.4, y, .75, cor)
        tubo([(CX - 3.4 + i * .28, y * (1 - i / 20) ** 1.5, 0) for i in range(21)], .13, cor, t, .3)
    bloco(t, CX + 3.6, 0, 2.2, 4.6, "ok")


def prever_saida():
    t = tela()
    for i in range(7):
        pessoa((CX - 4.5 + i * 1.35, 0, 0))
    tubo([(CX + x / 10, -2.9 + 2.2 / (1 + math.exp(-x / 10 * 1.6)), 0) for x in range(-50, 51)], .1, "ok", t, .3)
    alvo((CX + 4.6, 0, 0)).scale = (1.3, 1.3, 1.3)


def outros_delineamentos():
    t = tela()
    for y, cor, vivos in ((1.9, "maquina", 6), (-1.6, "pessoa", 3)):
        bloco(t, CX, y - .8, 10.6, .14, "cinza", raio=.03)
        for i in range(8):
            bola(t, CX - 4.6 + i * 1.3, y, .45, cor if i < vivos else "cinza")
    tubo([(CX - 5, -3.6, 0), (CX + 4.8, -3.6, 0)], .09, "ok", t, .3)
    bola(t, CX + 5, -3.6, .3, "ok")


def medir_bem():
    t = tela()
    for cx, pts in ((CX - 2.9, ((-.3, .2), (.2, .3), (.1, -.3), (-.1, 0), (.35, -.05))), (CX + 2.9, ((1.2, .9), (1.6, 1.1), (1.3, 1.4), (1.0, 1.25), (1.55, .75)))):
        for r, cor, z in ((2.5, "folha", 0), (1.8, "risco", .1), (1.1, "folha", .2), (.45, "risco", .3)):
            cilindro(r, .2, (cx, 0, z), cor, t, brilho=.1)
        for x, y in pts:
            bola(t, cx + x, y, .17, "maquina", .5)


# capa: (parte do livro, escala, deslocamento para a direita, deslocamento para cima)
CAPAS = {"o_que_e_pesquisa": (1, .9, 0, 0), "porcentagem": (1, .76, 0, 0), "variaveis": (1, .95, 0, .1), "problema": (1, 1, 0, 0),
         "centro": (1, .84, .1, 0), "fontes": (1, .82, 0, -.3), "projeto": (1, .85, .1, 0), "forma": (1, 1, 0, 0),
         "delineamentos": (1, .95, .1, -2.1),
         "questionario": (2, .88, -.1, 0), "acaso": (2, .95, 0, 0), "amostra": (2, .84, -.1, .2), "margem": (2, 1, 0, 0), "hipotese": (2, .95, 0, -.4),
         "comparar": (3, .9, 0, 0), "categorias": (3, .95, 0, 0), "relacao": (3, .9, 0, 0), "comunicar": (3, .85, 0, -.6),
         "escolher_teste": (4, .9, 0, 0), "varias_explicacoes": (4, .9, 0, 0), "prever_saida": (4, .85, 0, .2), "outros_delineamentos": (4, .88, 0, .3), "medir_bem": (4, .9, 0, 0)}


def enquadrar(escala, dx, dy):
    """Encolhe a composição em torno do seu centro e a desloca, para nada ficar cortado na borda."""
    soltos = [o for o in bpy.context.scene.collection.objects if o.parent is None and o.type not in ("CAMERA", "LIGHT")]
    g = vazio("quadro", ((1 - escala) * CX + dx, 0, 0))
    a = math.radians(58)
    g.location.y, g.location.z = dy * math.cos(a), dy * math.sin(a)
    g.scale = (escala,) * 3
    for o in soltos:
        o.parent = g


if __name__ == "__main__":
    nome = os.environ["CAPA"]
    parte, *quadro = CAPAS[nome]
    cenario_capa(parte)
    globals()[nome]()
    enquadrar(*quadro)
    renderizar_capa(os.environ["SAIDA"])

"""Cenas de frente para a câmera: tudo é desenhado no plano XY da `tela`, de -8 a 8 na largura e de -4,5 a 4,5 na altura."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import bpy
from comum import *
from objetos import tubo

br = lambda v, c=2: f"{v:.{c}f}".replace(".", ",")
_malhas = {}


def abrir(segundos):
    nova_cena(segundos)
    t = vazio("tela")
    t.rotation_euler = (math.radians(58), 0, 0)
    return t


def rotulo(tela, frase, x, y, tamanho=0.45, cor="tinta", z=0.4):
    o = texto(frase, (x, y, z), tamanho, cor, tela)
    o.rotation_euler = (0, 0, 0)
    return o


def legenda(tela, frase, de, ate=None, cor="tinta"):
    visivel(rotulo(tela, frase, 0, -4.05, 0.52, cor), de, ate)


def chave(obj, quando, pos=None, escala=None, giro=None):
    if pos is not None:
        obj.location = pos
        obj.keyframe_insert("location", frame=seg(quando))
    if escala is not None:
        obj.scale = escala
        obj.keyframe_insert("scale", frame=seg(quando))
    if giro is not None:
        obj.rotation_euler = (0, 0, giro)
        obj.keyframe_insert("rotation_euler", frame=seg(quando))


def bolinha(tela, raio, pos, cor="maquina", brilho=0.12):
    """Esfera leve: todas do mesmo raio e cor dividem a mesma malha."""
    k = (raio, cor, brilho)
    if k not in _malhas:
        o = esfera(raio, pos, cor, tela, brilho)
        _malhas[k] = o.data
        return o
    o = bpy.data.objects.new("bolinha", _malhas[k])
    bpy.context.scene.collection.objects.link(o)
    o.parent = tela
    o.location = pos
    return o


def ficha(tela, frase, pos, cor="maquina", w=1.1, h=0.8, tamanho=0.4):
    g = vazio("ficha", pos)
    g.parent = tela
    caixa((w, h, 0.18), (0, 0, 0), cor, g, raio=0.06, brilho=0.1)
    t = texto(frase, (0, 0, 0.2), tamanho, "tinta", g)
    t.rotation_euler = (0, 0, 0)
    return g


def traco(tela, pontos, raio=0.05, cor="cinza", brilho=0.1):
    return tubo([(x, y, 0.05) for x, y in pontos], raio, cor, tela, brilho)


def fim():
    renderizar(os.environ["SAIDA"])

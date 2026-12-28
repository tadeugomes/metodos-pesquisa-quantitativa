"""Figuras de dados dos capítulos, com os valores lidos de dados/. Chamado por figuras.py."""
from figuras import *
import re


def cempre(recorte):
    """Contagem de empresas por seção (letra) e o total, da tabela 9582 do IBGE."""
    d = pd.read_csv(DADOS / f"cempre_{recorte}.csv").iloc[1:]
    v = pd.Series(pd.to_numeric(d["V"], errors="coerce").values, index=d["D4N"].values)
    secoes = v[[i for i in v.index if len(i) > 1 and i[1] == " "]]
    return secoes.rename(lambda i: i[0]), v["Total"]


def sobrevivencia(ano="2017"):
    d = pd.read_csv(DADOS / "demografia_sobrevivencia_empresas.csv")
    d = d[(d["D2N"] == ano) & (d["D4N"] == "Total") & (d["D5N"] == "Total")]
    return pd.to_numeric(d.set_index("D3N")["V"], errors="coerce")


def capitulo_1():
    s = sobrevivencia()
    itens = [("Nasceram", 100, "maquina", "")] + [
        (f"Depois de {k} ano{'s' if k > 1 else ''}", s[f"Taxa de {k} ano{'s' if k > 1 else ''} de sobrevivência"],
         "maquina" if k < 3 else "risco", "") for k in range(1, 6)]
    barras("pesquisa-fig-sobrevive", itens, "Empresas de 2017 ainda ativas a cada ano: 76,2% depois de um ano, menos da metade a partir do terceiro.",
           maximo=100, passo=46)
    ma, tma = cempre("maranhao")
    brasil, tbr = cempre("brasil")
    g = ma["G"]
    barras("porcentagem-fig-cempre", [
        ("das empresas do Maranhão", 100 * g / tma, "maquina", f"  de {br(tma)}"),
        ("do comércio do Brasil", 100 * g / brasil["G"], "distancia", f"  de {br(brasil['G'])}"),
        ("de todas as empresas do Brasil", 100 * g / tbr, "pessoa", f"  de {br(tbr)}")],
        "As mesmas 69.518 empresas em três denominadores: 41,4% do Maranhão, 2,4% do comércio do Brasil e 0,7% do Brasil.",
        maximo=52, passo=62, esq=340)


def capitulo_2():
    n = pd.read_csv(DADOS / "demografia_nascimentos_por_faixa.csv")
    barras("variaveis-fig-nascimentos", [(f, 100 * v / n["nascimentos"].sum(), "maquina", f"  {br(v)} empresas")
                                         for f, v in zip(n["faixa"], n["nascimentos"])],
           "Empresas nascidas em 2021 por faixa de pessoal: 93,0% de 1 a 9, 6,3% de 10 a 49 e 0,7% com 50 ou mais.",
           maximo=125, passo=56, esq=280)
    itens = []
    for nome, recorte, cor in (("Maranhão", "maranhao", "maquina"), ("Brasil", "brasil", "distancia")):
        s, t = cempre(recorte)
        itens.append((nome, 100 * s["G"] / t, cor, ""))
    barras("variaveis-fig-comercio", itens, "Comércio no total de empresas: 41,4% no Maranhão e 27,4% no Brasil.", maximo=60, passo=56, esq=160)


SALARIOS = [2.0, 2.0, 2.2, 2.5, 2.5, 2.6, 2.8, 3.4, 25.0]


def capitulo_3():
    corpo = []
    for i, v in enumerate(SALARIOS):
        x, h = 14 + i * 120, v * 8.4
        cor = "pessoa" if v > 5 else "maquina"
        corpo += [ret(x, 250 - h, 92, h, cor), texto(x + 46, 278, br(v, 1), 25, cor, "middle", 800)]
    corpo.append(texto(954, 60, "diretor", 23, "pessoa", "end", 700))
    y = 250 - 5 * 8.4
    corpo += [linha(8, y, 1092, y, "ok", 4, 'stroke-dasharray="10 7"'), texto(8, y - 10, "média 5,0", 24, "ok", peso=800)]
    gravar("centro-fig-salarios", corpo, 288, "Nove salários: oito entre 2 e 3,4 mil reais e o do diretor, de 25 mil. A média é 5 mil.")


CIDADES = {"SAO LUIS": "São Luís", "SAO JOSE DE RIBAMAR": "São José de Ribamar", "IMPERATRIZ": "Imperatriz",
           "PRESIDENTE DUTRA": "Presidente Dutra", "BARRA DO CORDA": "Barra do Corda", "BALSAS": "Balsas",
           "ACAILANDIA": "Açailândia", "BACABAL": "Bacabal", "CODO": "Codó", "PINHEIRO": "Pinheiro",
           "AMARANTE DO MARANHAO": "Amarante do Maranhão"}
ILHA = ["SAO LUIS", "SAO JOSE DE RIBAMAR"]


def postos():
    return pd.read_csv(DADOS / "postos_gasolina_ma_2025.csv")


def gravar_postos():
    """Leva os 236 preços para a biblioteca dos simuladores."""
    import json
    import re
    p = postos()
    dados = {n: [round(float(v), 3) for v in p.loc[p["municipio"] == c, "preco_medio"]] for c, n in CIDADES.items()}
    arquivo = RAIZ / "tema" / "sim.html"
    t = re.sub(r"const POSTOS = .*? /\*postos\*/", lambda _: "const POSTOS = " + json.dumps(dados, ensure_ascii=False, separators=(",", ":")) + "; /*postos*/",
               arquivo.read_text(encoding="utf-8"))
    arquivo.write_text(t, encoding="utf-8", newline="\n")


def histograma(grupos, faixa, inicio, fim, base, alto, X, maximo=None):
    """grupos: [(valores, cor)], empilhados."""
    bordas = np.round(np.arange(inicio, fim + faixa / 2, faixa), 4)
    contas = [np.histogram(v, bins=bordas)[0] for v, _ in grupos]
    maximo = maximo or sum(contas).max()
    corpo, pe = [], np.zeros(len(bordas) - 1)
    for c, (_, cor) in zip(contas, grupos):
        for i, n in enumerate(c):
            if n:
                h = n / maximo * alto
                corpo.append(ret(X(bordas[i]) + 1, base - pe[i] - h, X(bordas[i + 1]) - X(bordas[i]) - 2, h, cor, 'rx="2"'))
                pe[i] += h
    return corpo


def eixo(X, marcas, y, casas=0, esq=None, dir_=None):
    return [linha(esq or X(marcas[0]), y, dir_ or X(marcas[-1]), y)] + [
        texto(X(m), y + 28, br(m, casas), 22, "fraco", "middle") for m in marcas]


def capitulo_5():
    s = pd.read_csv(DADOS / "demografia_sobrevivencia_empresas.csv")
    s = s[s["D4N"].astype(str).str.startswith("G ") & (s["D2N"] == "2018") & (s["D3N"] == "Taxa de 3 anos de sobrevivência")]
    s = s.set_index("D5N")["V"].astype(float)
    barras("projeto-fig-porte", [(f, s[f], c, "") for f, c in (("1 a 9 pessoas", "risco"), ("10 a 49 pessoas", "maquina"), ("50 ou mais pessoas", "maquina"))],
           "Sobrevivência em três anos no comércio: 49,1% de 1 a 9 pessoas, 73,2% de 10 a 49 e 73,4% com 50 ou mais.", maximo=100, passo=58, esq=280)

    # quatro desenhos para a aposta
    corpo = []
    formas = [("1. Um pico central", [1, 3, 6, 9, 10, 9, 6, 3, 1]), ("2. Uniforme", [6] * 9),
              ("3. Dois picos", [2, 7, 10, 5, 2, 4, 6, 3, 1]), ("4. Decrescente", [10, 7, 5, 4, 3, 2, 1.5, 1, .7])]
    for k, (nome, alturas) in enumerate(formas):
        x0 = 10 + k * 275
        corpo += [ret(x0 + i * 27, 180 - h * 15, 25, h * 15, "maquina", 'rx="2"') for i, h in enumerate(alturas)]
        corpo += [linha(x0 - 4, 180, x0 + 246, 180), texto(x0 + 121, 214, nome, 24, None, "middle", 700)]
    gravar("forma-fig-aposta", corpo, 226, "Quatro formas possíveis: um pico central, uniforme, dois picos e decrescente.")

    p = postos()
    ilha = p["municipio"].isin(ILHA)
    a, b = p.loc[ilha, "preco_medio"], p.loc[~ilha, "preco_medio"]
    X = lambda v: 60 + (v - 5.3) / 1.8 * 1000
    corpo = histograma([(a, "maquina"), (b, "pessoa")], .1, 5.3, 7.1, 220, 190, X)
    m = p["preco_medio"].mean()
    corpo += eixo(X, [5.4, 5.6, 5.8, 6.0, 6.2, 6.4, 6.6, 6.8, 7.0], 222, 2, 60, 1060)
    corpo += [linha(X(m), 60, X(m), 220, "ok", 4, 'stroke-dasharray="9 6"'), texto(X(m) + 8, 78, f"média {br(m, 2)}", 24, "ok", peso=800),
              texto(330, 40, f"Ilha: {len(a)} postos, média {br(a.mean(), 2)}", 25, "maquina", peso=800),
              texto(620, 130, f"Continente: {len(b)} postos, média {br(b.mean(), 2)}", 25, "pessoa", peso=800)]
    gravar("forma-fig-ilha", corpo, 258, "Histograma dos 236 postos, com um pico perto de 5,70, formado pela Ilha, e outro perto de 6,25, no continente.")

    lojas = sorted(pd.read_csv(DADOS / "rede_12_lojas.csv")["faturamento_mil"])
    q1, q2, q3 = np.quantile(lojas, [.25, .5, .75])
    corpo = []
    for i, v in enumerate(lojas):
        x = 10 + i * 88 + (i // 3) * 12
        corpo += [ret(x, 40, 76, 54, ("maquina", "distancia", "distancia", "maquina")[i // 3], 'rx="10"'),
                  f'<text x="{x + 38}" y="76" font-size="27" font-weight="800" text-anchor="middle" fill="var(--folha)">{v}</text>']
    for k, (nome, v, cor) in enumerate((("Q1", q1, "distancia"), ("mediana", q2, "ok"), ("Q3", q3, "distancia"))):
        x = 10 + (k + 1) * 264 + k * 12 + 0
        corpo += [linha(x, 24, x, 110, cor, 5), texto(x, 138, f"{nome} = {br(v)}", 26, cor, "middle", 800)]
    gravar("forma-fig-quartis", corpo, 150, "As doze lojas em ordem de faturamento, divididas em quatro grupos de três: Q1 90, mediana 100 e Q3 110.")

    X = lambda v: 60 + (v - 30) / 140 * 980
    corpo = [linha(X(70), 70, X(q1), 70, "distancia", 5), linha(X(q3), 70, X(130), 70, "distancia", 5),
             linha(X(70), 48, X(70), 92, "distancia", 5), linha(X(130), 48, X(130), 92, "distancia", 5),
             f'<rect x="{X(q1):.0f}" y="34" width="{X(q3) - X(q1):.0f}" height="72" rx="6" fill="var(--distancia)" fill-opacity=".25" stroke="var(--distancia)" stroke-width="5"/>',
             linha(X(q2), 34, X(q2), 106, "ok", 7), circulo(X(40), 70, 10, "risco"), circulo(X(160), 70, 10, "risco"),
             texto(X(40), 44, "L01", 22, "risco", "middle", 700), texto(X(160), 44, "L06", 22, "risco", "middle", 700),
             texto(X(q1) - 8, 24, "Q1 90", 22, "distancia", "end", 700), texto(X(q3) + 8, 24, "Q3 110", 22, "distancia", "start", 700),
             texto(X(q2), 24, "mediana", 22, "ok", "middle", 700)] + eixo(X, range(40, 161, 20), 124)
    gravar("forma-fig-boxplot", corpo, 158, "Boxplot do faturamento: caixa de 90 a 110, mediana 100, hastes de 70 a 130 e pontos isolados em 40 e 160.")

    c = pd.read_csv(DADOS / "cvm_receita_2024.csv")["receita_bi"]
    X = lambda v: 60 + v / 52 * 1000
    corpo = histograma([(c.clip(upper=51), "maquina")], 2, 0, 52, 210, 180, X)
    corpo += eixo(X, [0, 10, 20, 30, 40, 50], 212, 0, 60, 1064)
    for v, nome, cor, y in ((c.median(), "mediana", "distancia", 50), (c.mean(), "média", "ok", 90)):
        corpo += [linha(X(v), 20, X(v), 210, cor, 4, 'stroke-dasharray="9 6"'), texto(X(v) + 10, y, f"{nome} {br(v, 1)}", 25, cor, peso=800)]
    corpo.append(texto(1056, 168, f"{(c > 50).sum()} companhias acima de 50", 22, "fraco", "end"))
    gravar("forma-fig-cvm", corpo, 246, "Histograma da receita das 449 companhias: a maior parte perto de zero e uma cauda longa à direita.")


def curva(X, a, b, base, alto, media=0.0, desvio=1.0, fechada=False):
    """Caminho SVG da curva normal entre a e b."""
    v = np.linspace(a, b, 120)
    d = "M" + " L".join(f"{X(x):.1f} {base - alto * np.exp(-((x - media) / desvio) ** 2 / 2):.1f}" for x in v)
    return d + (f" L{X(b):.1f} {base} L{X(a):.1f} {base} Z" if fechada else "")


def capitulo_7():
    X = lambda g: 550 + (g - 500) * 14
    corpo = [f'<path d="{curva(X, a, b, 200, 180, 500, 10, True)}" fill="var(--maquina)" fill-opacity="{o}"/>'
             for a, b, o in ((490, 510, .75), (480, 490, .45), (510, 520, .45), (470, 480, .2), (520, 530, .2))]
    corpo.append(f'<path d="{curva(X, 464, 536, 200, 180, 500, 10)}" fill="none" stroke="var(--maquina)" stroke-width="5"/>')
    corpo += eixo(X, range(470, 531, 10), 202, 0, 46, 1054)
    for y, d, r, cor in ((256, 10, "68%", "ok"), (292, 20, "95%", "pessoa"), (328, 30, "99,7%", "distancia")):
        corpo += [linha(X(500 - d), y, X(500 + d), y, cor, 4)] + [linha(X(500 + s * d), y - 8, X(500 + s * d), y + 8, cor, 4) for s in (-1, 1)]
        corpo += [f'<rect x="495" y="{y - 16}" width="110" height="32" rx="8" fill="var(--folha)"/>', texto(550, y + 9, r, 27, cor, "middle", 800)]
    gravar("acaso-fig-regra", corpo, 348, "Curva normal do peso dos pacotes: 68% entre 490 e 510 g, 95% entre 480 e 520 g e 99,7% entre 470 e 530 g.")


def capitulo_9():
    from math import ceil
    n0 = 1.96 ** 2 * .25 / .05 ** 2
    itens = [("Postos da ANP no Maranhão", 236), ("Empresas do Maranhão", 168098), ("Empresas do Brasil", 10607110)]
    barras("margem-fig-populacao", [(f"{n}: {br(N)}", ceil(n0 / (1 + (n0 - 1) / N)), "maquina" if k else "pessoa", "") for k, (n, N) in enumerate(itens)],
           "Amostra necessária: 147 postos em 236, 384 empresas em 168.098 e 385 empresas em 10.607.110.", maximo=400, passo=58, esq=480, unidade=" na amostra", casas=0)


def bandeira(casos=10000):
    p = postos()
    p = p[p["municipio"] == "SAO LUIS"]
    v, n = p["preco_medio"].to_numpy(), int((p["bandeira"] == "de rede").sum())
    real = p.loc[p["bandeira"] == "de rede", "preco_medio"].mean() - p.loc[p["bandeira"] == "branca", "preco_medio"].mean()
    r = np.random.default_rng(1)
    d = np.array([(q := r.permutation(v))[:n].mean() - q[n:].mean() for _ in range(casos)])
    return real, d


def capitulo_10():
    real, d = bandeira()
    X = lambda c: 550 + c * 52
    bordas = np.arange(-9, 9.01, .5)
    n, _ = np.histogram(d * 100, bins=bordas)
    corpo = []
    for a, k in zip(bordas, n):
        h = k / n.max() * 170
        if k:
            corpo.append(ret(X(a) + 1, 190 - h, 24, h, "risco" if abs(a + .25) >= real * 100 - .25 else "maquina", 'rx="2"'))
    corpo += eixo(X, range(-8, 9, 2), 192, 0, 70, 1030)
    corpo += [linha(X(real * 100), 60, X(real * 100), 190, "pessoa", 5), texto(X(real * 100) + 10, 78, f"diferença observada: {br(real * 100, 0)}", 24, "pessoa", peso=800),
              texto(70, 40, "diferença entre as médias, em centavos", 22, "fraco")]
    gravar("hipotese-fig-bandeira", corpo, 228, f"Diferenças produzidas pelo acaso, de -8 a 8 centavos, com centro em zero. A diferença observada, {br(real * 100, 1)} centavos, está na cauda direita.")


def reta(x, y):
    """Reta de menor soma dos quadrados: (ponto de partida, inclinação)."""
    inclinacao, partida = np.polyfit(x, y, 1)
    return partida, inclinacao


def nuvem(r, casos=36, semente=5):
    """Pontos com média 0, desvio 1 e correlação exatamente igual a r."""
    acaso = np.random.default_rng(semente)
    x, w = acaso.normal(size=(2, casos))
    x = (x - x.mean()) / x.std()
    w = w - w.mean() - (w * x).mean() * x
    return x, r * x + np.sqrt(1 - r * r) * w / w.std()


def capitulo_13():
    lojas = pd.read_csv(DADOS / "rede_12_lojas.csv")
    X, Y = (lambda v: 90 + v * 88), (lambda v: 262 - v * 1.4)
    corpo = []
    for v in range(0, 181, 60):
        corpo += [linha(90, Y(v), 1060, Y(v), "linha", 2), texto(78, Y(v) + 8, str(v), 21, "fraco", "end")]
    corpo += [texto(X(v), 290, str(v), 21, "fraco", "middle") for v in range(0, 11, 2)]
    corpo += [texto(90, 312, "anúncios (horizontal) e faturamento (vertical)", 20, "fraco"),
              linha(X(8), 20, X(8), 262, "pessoa", 4, 'stroke-dasharray="9 6"'), texto(X(8) - 12, 34, "loja nova: 8 mil", 23, "pessoa", "end", 800)]
    corpo += [circulo(X(a), Y(f), 11, "maquina") for a, f in zip(lojas.anuncios_mil, lojas.faturamento_mil)]
    gravar("relacao-fig-lojas", corpo, 318, "Doze lojas: quanto maior o anúncio, maior o faturamento. A loja nova anunciaria 8 mil.")

    curva_x = np.linspace(-1.7, 1.7, 36)
    curva_y = curva_x ** 2 + np.random.default_rng(3).normal(scale=.18, size=36)
    curva_y = (curva_y - curva_y.mean()) / curva_y.std()
    curva_y -= (curva_x * curva_y).mean() / (curva_x ** 2).mean() * curva_x
    corpo = []
    for k, (rotulo, (x, y)) in enumerate([("r = 0,9", nuvem(.9)), ("r = 0,4", nuvem(.4)), ("r = −0,8", nuvem(-.8)), ("r = 0", (curva_x, curva_y))]):
        cx = 137 + k * 275
        corpo += [f'<rect x="{cx - 125}" y="4" width="250" height="176" rx="12" fill="none" stroke="var(--linha)" stroke-width="2"/>']
        corpo += [circulo(cx + a * 44, 92 - b * 31, 6, "risco" if k == 3 else "maquina") for a, b in zip(x, y)]
        corpo.append(texto(cx, 212, rotulo, 26, "risco" if k == 3 else "maquina", "middle", 800))
    gravar("relacao-fig-nuvens", corpo, 222, "Quatro gráficos de pontos, com correlação de 0,9, 0,4, menos 0,8 e, em uma curva em U, zero.")

    d = pd.read_csv(DADOS / "gasolina_etanol_148_postos.csv")
    a, b = reta(d.gasolina, d.etanol)
    X, Y = (lambda v: 90 + (v - 5.4) * 560), (lambda v: 262 - (v - 3.6) * 105)
    corpo = []
    for v in (4, 5, 6):
        corpo += [linha(90, Y(v), 1040, Y(v), "linha", 2), texto(78, Y(v) + 8, br(v, 0), 21, "fraco", "end")]
    corpo += [texto(X(v), 290, br(v, 1), 21, "fraco", "middle") for v in (5.5, 6, 6.5, 7)]
    corpo += [circulo(X(g), Y(e), 6.5, "maquina", 'opacity=".55"') for g, e in zip(d.gasolina, d.etanol)]
    corpo += [linha(X(5.45), Y(a + b * 5.45), X(7.05), Y(a + b * 7.05), "ok", 5),
              linha(X(5.45), Y(.7 * 5.45), X(7.05), Y(.7 * 7.05), "risco", 4, 'stroke-dasharray="10 7"'),
              texto(X(6.35), Y(4.02), "70% do preço da gasolina", 23, "risco", peso=800),
              texto(90, 24, "etanol (R$ por litro)", 21, "fraco"), texto(1080, 252, "gasolina (R$ por litro)", 21, "fraco", "end")]
    gravar("relacao-fig-etanol", corpo, 298, "Preço da gasolina e do etanol em 148 postos: os dois preços crescem juntos, e todos os pontos ficam acima da linha de 70 por cento.")


def reta_logistica(x, y, passos=30):
    """Regressão logística com uma variável, por Newton: (partida, inclinação)."""
    M, b = np.column_stack([np.ones(len(x)), x]), np.zeros(2)
    for _ in range(passos):
        p = 1 / (1 + np.exp(-M @ b))
        b += np.linalg.solve(M.T @ (M * (p * (1 - p))[:, None]), M.T @ (y - p))
    return b


def capitulo_17():
    """Prever um sim ou não: companhias com prejuízo, pela receita."""
    d = pd.read_csv(DADOS / "cvm_receita_2024.csv")
    x, y = np.log10(d.receita_bi * 1000), (d.lucro_bi <= 0).astype(int)
    a, b = reta_logistica(x.to_numpy(), y.to_numpy())
    p = lambda v: 1 / (1 + np.exp(-(a + b * v)))
    X, Y = (lambda v: 110 + v * 172), (lambda v: 210 - v * 180)
    corpo = []
    for v in (0, .5, 1):
        corpo += [linha(110, Y(v), 1060, Y(v), "linha", 2), texto(98, Y(v) + 8, f"{v:.0%}", 21, "fraco", "end")]
    corpo += [texto(X(k), 244, r, 21, "fraco", "middle") for k, r in enumerate(["1 mi", "10 mi", "100 mi", "1 bi", "10 bi", "100 bi"])]
    corpo += [f'<circle cx="{X(v):.0f}" cy="{Y(k):.0f}" r="6" fill="var(--{"risco" if k else "maquina"})" opacity=".35"/>' for v, k in zip(x, y) if 0 <= v <= 5.6]
    corpo.append('<polyline fill="none" stroke="var(--ok)" stroke-width="6" points="' + " ".join(f"{X(v):.0f},{Y(p(v)):.0f}" for v in np.linspace(0, 5.5, 56)) + '"/>')
    corpo += [texto(X(4.4), Y(.86), "tiveram prejuízo", 22, "risco", peso=800), texto(X(.02), Y(.07), "tiveram lucro", 22, "maquina", peso=800)]
    gravar("prever-fig-curva", corpo, 254, "Curva que desce: a probabilidade de prejuízo cai de 67% com receita de 10 milhões para 18% com 10 bilhões.")
    alvo = RAIZ / "capitulos" / "_prever-limiar.qmd"
    texto_sim = alvo.read_text(encoding="utf-8")
    dados = ",".join(f"[{p(v):.3f},{k}]" for v, k in zip(x, y))
    alvo.write_text(re.sub(r"const D = \[.*?\]\S /\*companhias\*/", f"const D = [{dados}]; /*companhias*/", texto_sim, flags=re.S), encoding="utf-8", newline="\n")


def main():
    gravar_postos()
    for nome, funcao in list(globals().items()):
        if nome.startswith("capitulo_"):
            funcao()
    print("figuras dos capítulos gravadas")

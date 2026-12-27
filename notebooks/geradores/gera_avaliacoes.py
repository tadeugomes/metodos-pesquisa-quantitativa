# -*- coding: utf-8 -*-
"""Gera as avaliacoes do livro: av1 (cap. 6), av2 (cap. 10), av3 e prova-final (cap. 14).

O repositorio e publico: aqui ficam so os enunciados. Os gabaritos e a Parte A da prova
final ficam na pasta gabaritos/, que o Git ignora.

Uso: python notebooks/geradores/gera_avaliacoes.py [av1 av2 av3 prova]
"""
import sys

from livro import UTIL, campos, code, gerar, md, preparar

DESENHO = '''
import matplotlib.pyplot as plt
from scipy import stats
AZUL, AMBAR, VERDE, CORAL, VIOLETA = "#2f5bea", "#8f5b00", "#0b7a5e", "#c2371d", "#6d3bd1"


def decidido(descricao, escolha, opcoes, esperado, **modo):
    """Confere o número que a sua decisão produziu."""
    if escolha not in opcoes:
        print(f"  [--] {descricao}: escolha na lista e execute de novo")
    else:
        conferir(descricao, opcoes[escolha], esperado, **modo)
'''
CVM = {"cvm": "cvm_receita_2024.csv"}


def capa(titulo, sobre, partes, regras):
    linhas = "\n".join(f"| {a} | {b} | {c} |" for a, b, c in partes)
    itens = "\n".join(f"{i}. {r}" for i, r in enumerate(regras, 1))
    return [md(f"# {titulo}\n\n{sobre}\n\n| Parte | O que você faz | Pontos |\n|---|---|---|\n{linhas}\n\n**Como fazer**\n\n{itens}"),
            campos("Identificação", [("nome", "Nome completo"), ("matricula", "Matrícula")]),
            md("## Preparação\n\nExecute as duas células. Não é preciso mudar nada nelas."), UTIL]


def questao(rotulo, texto, variavel, titulo_campo="A sua resposta", pedido="Escreva em duas ou três frases."):
    return [md(f"### {rotulo}\n\n{texto}"), campos(titulo_campo, [(variavel, pedido)])]


def decisao(titulo, itens):
    """itens = [(variavel, pergunta, opcoes)]; chega em branco."""
    linhas = [f'#@title {titulo} {{ display-mode: "form" }}']
    for var, pergunta, opcoes in itens:
        lista = ", ".join(f'"{o}"' for o in ["escolha"] + opcoes)
        linhas += [f"#@markdown {pergunta}", f'{var} = "escolha" #@param [{lista}]']
    linhas.append("print(" + ", ".join(var for var, _, _ in itens) + ', sep=" | ")')
    return code("\n".join(linhas))


REGISTRO = [md("""## Registro do uso de IA

Quem usou um assistente registra. Quem não usou escreve "não usei". O registro não tira pontos; a omissão é falta de honestidade acadêmica."""),
            campos("Registro do uso de IA", [("ia_pedido", "O que você pediu?"), ("ia_conferi", "Como conferiu a resposta?"), ("ia_mudei", "O que você mudou?")])]


def entrega(nomes):
    lista = ", ".join(f'"{n}"' for n in nomes)
    return REGISTRO + [md("""## Antes de entregar

1. Menu **Ambiente de execução**, opção **Executar tudo**.
2. A célula abaixo responde `Registro completo.`
3. Compartilhe o link do notebook."""), code(f"conferir_registro({lista})")]


# ------------------------------------------------------------------ AV1
def av1():
    cel = capa("Avaliação 1. Descrever", "Reúne os capítulos 1 a 5: porcentagem, tipos de variável, centro, dispersão e forma.",
               [("A. Conceitos", "Cinco questões curtas, sem conta", 35), ("B. Prática", "Descreve o lucro das companhias abertas", 35), ("Projeto", "Primeira entrega do seu projeto", 30)],
               ["A consulta é livre, inclusive a um assistente de IA, com registro no fim.", "Você não escreve código: escolhe, executa e escreve.",
                "O que vale nota é a **justificativa** e a **frase**. Os números já saem calculados."])
    cel.append(preparar(CVM, DESENHO))
    cel.append(md("# Parte A. Conceitos\n\nSete pontos cada."))
    A = [("A1. O tipo da variável", "Um banco registra de cada cliente: (a) o **bairro**; (b) a **faixa de renda** (até 2, de 2 a 5, mais de 5 salários); (c) o **valor da última compra**, em reais. Qual é o tipo de cada uma? Em qual delas a média faz sentido?"),
         ("A2. Duas equipes", "Duas equipes vendem em média R\\$ 50 mil por mês. O desvio padrão é de R\\$ 3 mil na primeira e de R\\$ 20 mil na segunda. O que isso muda para quem define a meta?"),
         ("A3. Unidades diferentes", "O preço da gasolina tem desvio de R\\$ 0,37 por litro. O salário tem desvio de R\\$ 900. Dá para dizer que o salário varia mais? O que você calcularia?"),
         ("A4. Dois morros", "O histograma do tempo de atendimento tem dois morros, um em 5 e outro em 20 minutos. A média é 12. O que você faria antes de escrever \"o atendimento leva 12 minutos\"?"),
         ("A5. O tamanho do aumento", "A parte de entregas atrasadas passou de 4% para 6%. O relatório diz: \"os atrasos subiram 2%\". O que está errado? Escreva a frase certa.")]
    for i, (t, q) in enumerate(A, 1):
        cel += questao(t, q, f"a{i}")
    cel.append(md("""# Parte B. O lucro das companhias abertas

São 449 companhias abertas, com o lucro de 2024 (CVM). Um lucro negativo é um **prejuízo**. No livro você descreveu a receita; agora a variável é outra. Sete pontos cada questão."""))
    cel += [md("### B1. O total certo\n\nA pergunta é: **das companhias de comércio, que parte teve prejuízo?**"),
            decisao("B1: por qual total você divide?", [("total_b1", "As companhias de comércio com prejuízo, divididas por...", ["todas as companhias", "as companhias com prejuízo", "as companhias de comércio"])]),
            code('''
cvm["lucro_mi"] = cvm["lucro_bi"] * 1000          # em milhões de reais
comercio = cvm[cvm["setor"] == "Comércio (Atacado e Varejo)"]
em_cima = (comercio["lucro_mi"] < 0).sum()
totais = {"todas as companhias": len(cvm), "as companhias com prejuízo": (cvm["lucro_mi"] < 0).sum(), "as companhias de comércio": len(comercio)}
for nome, total in totais.items():
    print(f"{em_cima} de {total:>3} ({nome}): {br(100 * em_cima / total, 1)}%")
print()
decidido("a sua escolha", total_b1, {k: 100 * em_cima / t for k, t in totais.items()}, 30.8, tolerancia=0.05)'''),
            campos("B1: a frase", [("b1", "Escreva a frase, com a contagem, o total, o ano e a fonte.")]),
            md("### B2. O centro\n\nQual medida descreve o lucro **típico** de uma companhia?"),
            decisao("B2: qual medida?", [("medida_b2", "O lucro típico é...", ["a média", "a mediana"])]),
            code('''
lucro = cvm["lucro_mi"]
centro = {"a média": lucro.mean(), "a mediana": lucro.median()}
print(f"média   R$ {br(centro['a média'], 1)} milhões")
print(f"mediana R$ {br(centro['a mediana'], 1)} milhões")
print(f"companhias com lucro menor que a média: {br(100 * (lucro < lucro.mean()).mean(), 0)}%")
print()
decidido("a sua escolha", medida_b2, centro, 95.2, tolerancia=0.05, unidade=" mi")'''),
            campos("B2: a justificativa", [("b2", "Por que essa medida, e não a outra? Use os números.")]),
            md("### B3. O espalhamento\n\nAs companhias de energia e as de construção variam na mesma proporção?"),
            code('''
nomes = {"Energia Elétrica": "energia", "Construção Civil, Mat. Constr. e Decoração": "construção"}
quadro = cvm[cvm["setor"].isin(nomes)].assign(setor=lambda d: d["setor"].map(nomes)).groupby("setor")["lucro_mi"].agg(
    companhias="size", media="mean", desvio=lambda v: v.std(ddof=0))
quadro["cv_%"] = 100 * quadro["desvio"] / quadro["media"]
print(quadro.round(1).to_string())
print()
conferir("CV da energia", quadro.loc["energia", "cv_%"], 125.5, tolerancia=0.1); conferir("CV da construção", quadro.loc["construção", "cv_%"], 257.9, tolerancia=0.1)'''),
            campos("B3: a comparação", [("b3", "Em qual setor o desvio em reais é maior? E em proporção da média? O que isso quer dizer?")]),
            md("### B4. A forma\n\nO desenho mostra as companhias com lucro entre −2 e 4 bilhões de reais. As outras ficam fora do quadro, para que o centro apareça."),
            code('''
fig, ax = plt.subplots(figsize=(10, 3.8))
ax.hist(lucro, bins=np.arange(-2000, 4001, 200), color=AZUL, edgecolor="white")
ax.axvline(lucro.mean(), color=VERDE, lw=3, label="média"); ax.axvline(lucro.median(), color=VIOLETA, lw=3, ls="--", label="mediana")
ax.set_xlabel("lucro de 2024 (R$ milhões). Fonte: CVM"); ax.set_ylabel("companhias"); ax.legend(); plt.show()
q1, q3 = lucro.quantile([.25, .75])
print(f"fora do desenho: {((lucro < -2000) | (lucro > 4000)).sum()} companhias, de {br(lucro.min())} a {br(lucro.max())} milhões")
print(f"quartis: {br(q1, 1)}  |  {br(lucro.median(), 1)}  |  {br(q3, 1)}")'''),
            campos("B4: a leitura", [("b4", "Entre que valores está a metade central? O que há nas duas pontas?")]),
            md("### B5. A decisão\n\nUma companhia lucrou R\\$ 500 milhões em 2024. O diretor diz: \"ficamos abaixo da média do mercado, foi um ano ruim\"."),
            code('''
print(f"lucro de 500 milhões: maior que o de {br(100 * (lucro < 500).mean(), 0)}% das companhias")
print()
conferir("companhias abaixo de 500 milhões", 100 * (lucro < 500).mean(), 75, tolerancia=0.6)'''),
            campos("B5: a resposta ao diretor", [("b5", "O diretor tem razão? Responda com um número e a medida que você usou.")]),
            md("# Projeto. Primeira entrega\n\nUse o que você guardou nos \"No seu projeto\" dos capítulos. Cinco pontos cada item."),
            campos("O seu projeto", [("p1", "1. **Problema:** uma pergunta que os dados possam responder, com lugar e período."),
                                     ("p2", "2. **Objetivo geral:** uma frase que começa por verbo no infinitivo."),
                                     ("p3", "3. **Fonte:** quem produz, de que ano, que linha a tabela tem, e o endereço."),
                                     ("p4", "4. **Variáveis:** duas ou três, com o tipo de cada uma e a medida de centro que você vai usar."),
                                     ("p5", "5. **Hipótese:** a sua resposta provisória, que os dados possam contrariar.")]),
            md("**6. A base abre?** Escreva o endereço do arquivo da sua base (ou o nome, se você o enviou para o Colab) e execute."),
            code('''
#@title A sua base { display-mode: "form" }
endereco = "" #@param {type:"string"}
separador = "," #@param [",", ";"]
if endereco:
    minha_base = pd.read_csv(endereco, sep=separador)
    print(minha_base.shape[0], "linhas e", minha_base.shape[1], "colunas"); print(minha_base.head(3).to_string())
else:
    print("escreva o endereço da base e execute de novo")''')]
    return cel + entrega(["nome", "matricula"] + [f"a{i}" for i in range(1, 6)] + [f"b{i}" for i in range(1, 6)] + [f"p{i}" for i in range(1, 6)] + ["endereco", "ia_pedido"])


# ------------------------------------------------------------------ AV2
def av2():
    cel = capa("Avaliação 2. Da amostra à população", "Reúne os capítulos 1 a 9: descrever uma base, planejar uma amostra e dar a margem de erro.\n\n**O caso:** uma locadora quer saber o preço do **etanol** no Maranhão, visitando poucos postos.",
               [("1. Descrever", "Descreve os 148 postos da lista", 40), ("2. Planejar", "Escolhe a técnica e o tamanho", 35), ("3. Sortear e estimar", "Sorteia e dá a margem", 25)],
               ["A consulta é livre, inclusive a um assistente de IA, com registro no fim.", "Você não escreve código: escolhe, executa e escreve.", "O que vale nota é a **decisão justificada** e a **frase**."])
    cel.append(preparar({"postos": "gasolina_etanol_148_postos.csv"}, DESENHO + '''
postos["grupo"] = np.where(postos["municipio"].isin(["SAO LUIS", "SAO JOSE DE RIBAMAR"]), "Ilha", "Interior")
etanol = postos["etanol"].to_numpy(); N = len(etanol)
'''))
    cel += [md("# Parte 1. Descrever\n\nCada linha é um posto que vende etanol, com o preço médio de 2025 (ANP). São 148 postos em 11 cidades."),
            code('''
fig, ax = plt.subplots(figsize=(10, 3.6))
for g, cor in (("Ilha", AZUL), ("Interior", AMBAR)):
    ax.hist(postos.loc[postos["grupo"] == g, "etanol"], bins=np.arange(4.3, 5.9, .1), color=cor, alpha=.75, edgecolor="white", label=g)
ax.set_xlabel("preço do etanol (R$ por litro). Fonte: ANP (2025)"); ax.set_ylabel("postos"); ax.legend(); plt.show()
quadro = postos.groupby("grupo")["etanol"].agg(postos="size", media="mean", desvio=lambda v: v.std(ddof=0))
quadro.loc["Todos"] = [N, etanol.mean(), etanol.std()]
print(quadro.round(2).to_string())
print()
conferir("média de todos", etanol.mean(), 4.82, unidade=" reais"); conferir("desvio de todos", etanol.std(), 0.31, unidade=" reais")'''),
            campos("1. A descrição", [("q1", "1a. Descreva o preço do etanol: casos, centro, espalhamento e forma, com a fonte. (15 pontos)"),
                                  ("q2", "1b. Um posto da Ilha cobra R$ 4,95. Pelo escore z do grupo dele, o preço é comum? Mostre a conta. (15 pontos)"),
                                  ("q8", "1c. A locadora quer um único preço de referência para todo o Maranhão. Você daria a média de todos? (10 pontos)")]),
            md("# Parte 2. Planejar\n\n### A técnica\n\nImagine que os preços ainda não são conhecidos: a locadora só tem a **lista** com o nome e a cidade dos 148 postos."),
            decisao("2a. Qual técnica?", [("tecnica", "Para representar a Ilha e o interior com poucas visitas, eu usaria...", ["os postos mais perto do escritório", "sorteio simples", "sorteio estratificado por região"])]),
            code('''
N_AMOSTRA = 30
acaso = np.random.default_rng(10)
ilha, interior = (postos.loc[postos["grupo"] == g, "etanol"].to_numpy() for g in ("Ilha", "Interior"))
n_ilha = round(N_AMOSTRA * len(ilha) / N)
modos = {
    "os postos mais perto do escritório": lambda: acaso.choice(ilha, N_AMOSTRA, replace=False).mean(),
    "sorteio simples": lambda: acaso.choice(etanol, N_AMOSTRA, replace=False).mean(),
    "sorteio estratificado por região": lambda: (len(ilha) * acaso.choice(ilha, n_ilha, replace=False).mean()
                                                 + len(interior) * acaso.choice(interior, N_AMOSTRA - n_ilha, replace=False).mean()) / N}
print("mil pesquisas de 30 postos, com o escritório na Ilha (valor verdadeiro: R$", br(etanol.mean(), 2) + ")")
for nome, sorteia in modos.items():
    m = np.array([sorteia() for _ in range(1_000)])
    print(f"  {nome:36s} média das pesquisas {br(m.mean(), 2)}   distância típica {br(100 * np.sqrt(((m - etanol.mean()) ** 2).mean()), 1)} centavos")
print("a sua escolha:", tecnica)'''),
            campos("2a. A justificativa", [("q3", "Por que essa técnica? Qual das três erra sempre para o mesmo lado, e por quê? (15 pontos)")]),
            md("### O tamanho\n\nA locadora também quer saber que **parte dos clientes** abasteceria com etanol. São 12 mil clientes. Ela aceita margem de 5 pontos, com 95% de confiança."),
            decisao("2b. O tamanho", [("clientes", "Quantos clientes sortear?", ["97", "385", "1.537", "12.000"])]),
            code('''
print("n = (1,96 ÷ margem)² × 0,25")
tamanhos = {}
for margem in (10, 5, 2.5):
    tamanhos[margem] = int(np.ceil((196 / margem) ** 2 * .25 - 1e-9))
    print(f"  margem de {br(margem, 1):>4} pontos: {br(tamanhos[margem])} clientes")
print()
decidido("a sua escolha", clientes, {"97": 97, "385": 385, "1.537": 1537, "12.000": 12000}, tamanhos[5], unidade=" clientes")'''),
            campos("2b. A justificativa", [("q4", "2b. Escreva a frase do plano: quantos, de que lista, com que margem e confiança. (10 pontos)"),
                                           ("q5", "2c. O gerente quer metade da margem. O que acontece com o número de clientes? Vale a pena? (10 pontos)")]),
            md("# Parte 3. Sortear e estimar\n\nEscolha a sua semente: os quatro últimos números da matrícula, por exemplo. Quem usar a mesma semente chega à mesma amostra."),
            code('''
#@title 3. O seu sorteio de 30 postos { display-mode: "form" }
semente = 2026 #@param {type:"integer"}
amostra = np.random.default_rng(semente).choice(etanol, 30, replace=False)
media, s = amostra.mean(), amostra.std(ddof=1); ep = s / np.sqrt(30)
print(f"semente {semente}: média {br(media, 2)}   desvio {br(s, 2)}")
print(f"erro padrão: {br(s, 2)} ÷ √30 = {br(ep, 3)}")
print(f"margem, com 95% de confiança: 2 × {br(ep, 3)} = {br(2 * ep, 2)}")
print(f"intervalo: de {br(media - 2 * ep, 2)} a {br(media + 2 * ep, 2)}")'''),
            campos("3. A estimativa", [("q6", "3a. Escreva a frase do relatório: estimativa, margem, confiança, número de postos, técnica e semente. (15 pontos)"),
                                       ("q7", "3b. Um colega, com outra semente, chegou a outro número. Um dos dois errou? Explique. (10 pontos)")])]
    return cel + entrega(["nome", "matricula"] + [f"q{i}" for i in range(1, 9)] + ["ia_pedido"])


# ------------------------------------------------------------------ AV3
def av3():
    return [md("""# Avaliação 3. O relatório do seu projeto

Este notebook já é um **relatório pronto**, sobre o preço da gasolina no Maranhão. Leia uma vez, executando as células. Depois:

1. troque **os valores da configuração** pelos da sua base;
2. menu **Ambiente de execução**, opção **Executar tudo**;
3. reescreva os textos marcados com ✏️, com os números que saíram.

| Peça | O que se avalia | Pontos |
|---|---|---|
| **Relatório** | Introdução, método, as quatro peças dos resultados, limites | 50 |
| **Notebook** | Executa do início ao fim, sem erro, com a sua base | 25 |
| **Apresentação** | Os cinco blocos, num slide | 25 |"""),
            campos("Identificação", [("nome", "Nome completo"), ("matricula", "Matrícula"), ("titulo", "Título do trabalho")]),
            md("""## Configuração: o que você troca

| Campo | O que escrever |
|---|---|
| `ARQUIVO` | O endereço do arquivo da sua base, ou o nome dele, se você o enviou para o Colab |
| `MEDIDA` | A coluna com a quantidade que a sua pergunta quer explicar |
| `GRUPO` | A coluna com as categorias que você compara |
| `OUTRA` | Uma segunda quantidade, para a reta. Deixe `""` se não houver |
| `UNIDADE` e `FONTE` | O que aparece nas figuras e embaixo delas |

Os nomes das colunas precisam ser **iguais** aos da base. Se um deles estiver errado, a próxima célula mostra a lista certa."""),
            code('''
ARQUIVO   = "exemplo"
SEPARADOR = ","
MEDIDA    = "gasolina"
GRUPO     = "regiao"
OUTRA     = "etanol"
UNIDADE   = "R$ por litro"
FONTE     = "ANP (2025). Elaboração própria."
print("base:", ARQUIVO, "| medida:", MEDIDA, "| grupos de:", GRUPO)'''),
            code('''
#@title Ler a base (não é preciso mudar nada aqui) { display-mode: "form" }
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

CORES = ["#2f5bea", "#8f5b00", "#0b7a5e", "#6d3bd1", "#c2371d", "#5b6785"]


def br(valor, casas=2):
    return f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def valor_p(p):
    return "p < 0,001" if p < .001 else f"p = {br(p, 3)}"


if ARQUIVO == "exemplo":
    # os 236 postos com gasolina; 148 deles também têm preço de etanol
    PASTA = "https://raw.githubusercontent.com/tadeugomes/metodos-pesquisa-quantitativa/main/dados/"
    try:
        bruta = pd.read_csv("dados/anp_precos_revenda_ma_2025.csv")
    except FileNotFoundError:
        bruta = pd.read_csv(PASTA + "anp_precos_revenda_ma_2025.csv")
    bruta = bruta[bruta["produto"].isin(["GASOLINA", "ETANOL"])]
    base = bruta.pivot_table(index=["cnpj_da_revenda", "municipio"], columns="produto", values="valor_venda").reset_index()
    base = base.rename(columns={"GASOLINA": "gasolina", "ETANOL": "etanol"}).dropna(subset=["gasolina"])
    base["regiao"] = np.where(base["municipio"].isin(["SAO LUIS", "SAO JOSE DE RIBAMAR"]), "Ilha de São Luís", "Interior")
else:
    base = pd.read_csv(ARQUIVO, sep=SEPARADOR)

faltam = [c for c in (MEDIDA, GRUPO, OUTRA) if c and c not in base.columns]
if faltam:
    raise SystemExit(f"Não achei a coluna {faltam}. As colunas da base são: {list(base.columns)}")
lidas = len(base)
dados = base.dropna(subset=[MEDIDA, GRUPO]).copy()
contagem = dados[GRUPO].value_counts()
if len(contagem) > 6:
    print(f"A coluna {GRUPO} tem {len(contagem)} grupos. Ficam no relatório só os 5 maiores: diga isso no método.")
    dados = dados[dados[GRUPO].isin(contagem.index[:5])]
    lidas = len(dados)
grupos = dados[GRUPO].value_counts().index.tolist()
print(f"{lidas} linhas lidas, {lidas - len(dados)} sem valor em {MEDIDA} ou {GRUPO}, {len(dados)} casos no relatório")
print("grupos:", grupos)'''),
            md("""# 1. Introdução ✏️

*O problema de gestão, a pergunta e a hipótese, em um ou dois parágrafos.*

Uma empresa de transporte abastece a frota em várias cidades do Maranhão e paga preços diferentes pelo mesmo litro. A pergunta deste relatório é: **o preço da gasolina é diferente na Ilha de São Luís e no interior do estado, em 2025?** A hipótese é que seja maior no interior, mais distante do porto por onde o combustível chega.

# 2. Método ✏️

*Fonte, casos, variáveis, desenho e testes. O que saiu da base e por quê.*

Os dados são da Série Histórica de Preços de Combustíveis (ANP, 2025). Cada caso é um posto, com a média do preço da gasolina comum nas coletas do ano. São os postos **pesquisados** pela ANP em 11 cidades, e não uma amostra sorteada de todos os postos do estado. A pesquisa é quantitativa, com dados secundários e desenho **correlacional**: compara grupos que já existiam. A diferença entre as médias foi avaliada pelo teste *t* de Welch, com nível de significância de 5%."""),
            md("# 3. Resultados\n\n## Peça 1. Tabela 1: quem são os casos"),
            code('''
tabela = dados.groupby(GRUPO)[MEDIDA].agg(casos="size", media="mean", mediana="median", desvio="std").loc[grupos]
tabela.loc["Todos"] = [len(dados), dados[MEDIDA].mean(), dados[MEDIDA].median(), dados[MEDIDA].std()]
tabela["casos"] = tabela["casos"].astype(int)
print(f"Tabela 1. {MEDIDA} por {GRUPO}, em {UNIDADE}")
print(tabela.round(2).to_string())
print("Fonte:", FONTE)'''),
            md("""✏️ *Diga o que a tabela mostra: casos, centro e espalhamento.*

A Tabela 1 traz 236 postos: 131 na Ilha e 105 no interior. O preço médio é de R\\$ 5,70 na Ilha e de R\\$ 6,31 no interior. No interior os preços também variam mais: o desvio padrão é de R\\$ 0,30, contra R\\$ 0,12.

## Peça 2. Figura 1: como eles se distribuem"""),
            code('''
fig, ax = plt.subplots(figsize=(10, 4))
faixas = np.histogram_bin_edges(dados[MEDIDA], bins=22)
for g, cor in zip(grupos, CORES):
    ax.hist(dados.loc[dados[GRUPO] == g, MEDIDA], bins=faixas, color=cor, alpha=.75, edgecolor="white", label=f"{g} ({(dados[GRUPO] == g).sum()})")
ax.set_xlabel(f"{MEDIDA} ({UNIDADE})"); ax.set_ylabel("casos"); ax.legend(title=GRUPO)
plt.tight_layout(); plt.show()
print(f"Figura 1. {MEDIDA} por {GRUPO}. Fonte: {FONTE}")'''),
            md("""✏️ *Descreva a forma. O leitor precisa ver a diferença antes do teste.*

A Figura 1 mostra dois morros quase separados: a maior parte dos postos da Ilha cobra menos que a maior parte dos postos do interior.

## Peça 3. O teste: a diferença é acaso?

Com dois grupos, a célula faz o teste *t*. Com três ou mais, faz a análise de variância (capítulo 16)."""),
            code('''
partes = [dados.loc[dados[GRUPO] == g, MEDIDA] for g in grupos]
if len(grupos) == 2:
    r = stats.ttest_ind(*partes, equal_var=False); ic = r.confidence_interval(.95)
    print(f"diferença ({grupos[0]} menos {grupos[1]}): {br(partes[0].mean() - partes[1].mean())} {UNIDADE}")
    print(f"intervalo de 95%: de {br(ic.low)} a {br(ic.high)}")
    print(f"t = {br(r.statistic)}; gl = {br(r.df, 0)}; {valor_p(r.pvalue)}")
elif len(grupos) > 2:
    r = stats.f_oneway(*partes)
    print(f"{len(grupos)} grupos: F = {br(r.statistic)}; {valor_p(r.pvalue)}")
else:
    print("Só há um grupo nesta coluna: não há o que comparar.")
if min(len(p) for p in partes) < 15:
    print("Atenção: há grupo com menos de 15 casos. Leia o resultado com cautela.")'''),
            md("""✏️ *A frase completa: quanto, em quem, com que incerteza.*

O litro custa em média **R\\$ 0,61 a mais no interior** (intervalo de 95%: de R\\$ 0,55 a R\\$ 0,67; *t* = 19,44; *p* < 0,001). Num tanque de 50 litros, são cerca de R\\$ 30.

### Outra quantidade, se houver"""),
            code('''
if OUTRA:
    par = dados[[MEDIDA, OUTRA]].dropna(); r = stats.linregress(par[MEDIDA], par[OUTRA])
    fig, ax = plt.subplots(figsize=(9, 4)); x = np.array([par[MEDIDA].min(), par[MEDIDA].max()])
    ax.scatter(par[MEDIDA], par[OUTRA], color=CORES[0], alpha=.6); ax.plot(x, r.intercept + r.slope * x, color=CORES[2], lw=3)
    ax.set_xlabel(MEDIDA); ax.set_ylabel(OUTRA); plt.tight_layout(); plt.show()
    print(f"Figura 2. {OUTRA} e {MEDIDA}, {len(par)} casos. Fonte: {FONTE}")
    print(f"{OUTRA} = {br(r.intercept)} {'+' if r.slope >= 0 else '−'} {br(abs(r.slope))} × {MEDIDA};  r = {br(r.rvalue)};  R² = {br(r.rvalue ** 2)}")
    print(f"a reta vale entre {br(x[0])} e {br(x[1])}")
else:
    print("Sem segunda quantidade nesta análise.")'''),
            md("""✏️ *Cada unidade de uma acompanha quanto da outra?*

Nos 148 postos que também vendem etanol, cada real a mais na gasolina acompanha R\\$ 0,67 a mais no etanol (R² = 0,72).

## Peça 4. O limite: o que não dá para dizer ✏️

Os postos não foram sorteados entre todos os do estado: o resultado vale para os pesquisados. O dado também não separa frete, concorrência e escala, e por isso a distância do porto continua sendo só uma explicação possível.

# 4. Conclusão ✏️

*A resposta à pergunta e a decisão que ela permite.*

A gasolina é mais cara no interior, e a diferença é grande o bastante para pesar no custo da frota. A recomendação é sair da Ilha de tanque cheio e negociar preço nas cidades do interior em que a frota mais abastece.

# 5. Referências ✏️

AGÊNCIA NACIONAL DO PETRÓLEO, GÁS NATURAL E BIOCOMBUSTÍVEIS (ANP). **Série histórica de preços de combustíveis**. Brasília, DF: ANP, 2025. Disponível em: <https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis>. Acesso em: 28 set. 2026.

# O slide da apresentação ✏️

| Bloco | No exemplo | No seu trabalho |
|---|---|---|
| 1. A pergunta | Onde a frota deve abastecer? | |
| 2. O dado | ANP, 236 postos, 2025 | |
| 3. O achado | 61 centavos a mais no interior | |
| 4. O limite | Não sei o motivo da diferença | |
| 5. A decisão | Sair da Ilha de tanque cheio | |""")] + REGISTRO + [md("""## Confira antes de entregar

1. **Executar tudo** termina sem erro, com a sua base.
2. Cada número do texto aparece na saída de uma célula.
3. Tabela e figuras têm número, título, unidade e fonte, e o texto cita cada uma.
4. Nenhuma frase usa verbo de causa, a menos que tenha havido sorteio dos grupos.
5. Não sobrou nenhum texto do exemplo.""")]


# ------------------------------------------------------------------ Prova final
def prova():
    cel = capa("Prova final. Parte B: prática", "Seis questões sobre as **449 companhias abertas**, com a receita e o lucro de 2024 (CVM). A Parte A, conceitual, é feita à parte, sem consulta.",
               [("B1 a B6", "Em cada questão: decidir, executar, conferir e escrever", "60 (10 cada)")],
               ["A consulta é permitida, inclusive a um assistente de IA, com registro no fim.", "Escolha na lista, execute a célula seguinte e leia a conferência. `[X ]` pede que você repense a escolha.",
                "Em cada questão, **4 pontos** são da decisão e **6**, da resposta escrita."])
    cel.append(preparar(CVM, DESENHO + '''
cvm["prejuizo"] = cvm["lucro_bi"] < 0
CONSTRUCAO, ENERGIA = "Construção Civil, Mat. Constr. e Decoração", "Energia Elétrica"
'''))
    cel += [md("## B1. O total\n\nA diretoria pergunta: **entre as companhias que tiveram prejuízo, que parte é da construção civil?**"),
            decisao("B1: por qual total você divide?", [("total_b1", "As companhias da construção com prejuízo, divididas por...", ["as companhias da construção", "as companhias com prejuízo", "todas as companhias"])]),
            code('''
construcao = cvm[cvm["setor"] == CONSTRUCAO]; em_cima = construcao["prejuizo"].sum()
totais = {"as companhias da construção": len(construcao), "as companhias com prejuízo": cvm["prejuizo"].sum(), "todas as companhias": len(cvm)}
for nome, total in totais.items():
    print(f"{em_cima} de {total:>3} ({nome}): {br(100 * em_cima / total, 1)}%")
print()
decidido("a sua escolha", total_b1, {k: 100 * em_cima / t for k, t in totais.items()}, 9.2, tolerancia=0.05)'''),
            campos("B1: a resposta", [("b1", "Escreva a frase. Ela mostra que a construção é um setor de risco? Por quê?")]),
            md("## B2. As medidas\n\nDescreva a receita **típica** do setor de energia elétrica com uma medida de centro e uma de espalhamento."),
            decisao("B2: as medidas", [("centro_b2", "O centro", ["média", "mediana"]), ("espalha_b2", "O espalhamento", ["desvio padrão", "quartis"])]),
            code('''
energia = cvm.loc[cvm["setor"] == ENERGIA, "receita_bi"]; q1, q3 = energia.quantile([.25, .75])
fig, ax = plt.subplots(figsize=(10, 3.4)); ax.hist(energia, bins=18, color=AZUL, edgecolor="white")
ax.set_xlabel("receita de 2024 (R$ bilhões). Fonte: CVM"); ax.set_ylabel("companhias"); plt.show()
print(f"{len(energia)} companhias   média {br(energia.mean(), 1)}   mediana {br(energia.median(), 1)}   desvio padrão {br(energia.std(ddof=0), 1)}   quartis {br(q1, 1)} e {br(q3, 1)}")
print()
decidido("o centro", centro_b2, {"média": energia.mean(), "mediana": energia.median()}, 4.3, tolerancia=0.05, unidade=" bi")
decidido("o espalhamento (1º quartil ou desvio)", espalha_b2, {"desvio padrão": energia.std(ddof=0), "quartis": q1}, 0.6, tolerancia=0.05, unidade=" bi")'''),
            campos("B2: a resposta", [("b2", "Escreva a frase com as duas medidas e diga o que no gráfico levou à escolha.")]),
            md("## B3. A amostra e a margem\n\nUm analista sorteou **100** das 449 companhias para estimar a parte com prejuízo. Depois calculou a margem, com 95% de confiança."),
            decisao("B3: metade da margem", [("n_b3", "Para cortar a margem pela metade, numa lista muito grande, seria preciso sortear...", ["150", "200", "400"])]),
            code('''
amostra = cvm.sample(100, random_state=2026); p = amostra["prejuizo"].mean(); ep = np.sqrt(p * (1 - p) / 100)
print(f"na amostra: {br(100 * p, 0)}% com prejuízo   erro padrão {br(100 * ep, 1)} pontos   margem {br(200 * ep, 1)} pontos")
print(f"intervalo de 95%: de {br(100 * (p - 2 * ep), 0)}% a {br(100 * (p + 2 * ep), 0)}%      nas 449: {br(100 * cvm['prejuizo'].mean(), 0)}%")
print()
decidido("a margem com a sua escolha", n_b3, {str(n): 200 * np.sqrt(p * (1 - p) / n) for n in (150, 200, 400)}, 100 * ep, tolerancia=0.05, unidade=" pontos")'''),
            campos("B3: a resposta", [("b3", "Escreva a frase da estimativa, com a margem. O intervalo contém o valor das 449?")]),
            md("## B4. O teste\n\nDuas perguntas:\n\n- **(a)** A **receita média** das companhias com lucro é diferente da das companhias com prejuízo?\n- **(b)** A **parte com prejuízo** é diferente entre as companhias maiores e as menores?"),
            decisao("B4: que teste responde a cada pergunta?", [("teste_a", "Pergunta (a)", ["teste t", "qui-quadrado"]), ("teste_b", "Pergunta (b)", ["teste t", "qui-quadrado"])]),
            code('''
com_lucro, com_prejuizo = cvm.loc[~cvm["prejuizo"], "receita_bi"], cvm.loc[cvm["prejuizo"], "receita_bi"]
t = stats.ttest_ind(com_lucro, com_prejuizo, equal_var=False)
cvm["porte"] = np.where(cvm["receita_bi"] > cvm["receita_bi"].median(), "maiores", "menores")
tabela = pd.crosstab(cvm["porte"], cvm["prejuizo"].map({True: "prejuízo", False: "lucro"}))
x2, p2, _, _ = stats.chi2_contingency(tabela, correction=False)
print(f"receita média: com lucro {br(com_lucro.mean(), 1)} ({len(com_lucro)})   com prejuízo {br(com_prejuizo.mean(), 1)} ({len(com_prejuizo)})   R$ bilhões")
print(tabela.to_string())
print()
if teste_a == "teste t": print(f"(a) t = {br(t.statistic, 2)}   p = {br(t.pvalue, 4)}")
if teste_b == "qui-quadrado": print(f"(b) χ² = {br(x2, 1)}   p {'< 0,001' if p2 < .001 else '= ' + br(p2, 3)}")
decidido("pergunta (a)", teste_a, {"teste t": 1, "qui-quadrado": 0}, 1, unidade=""); decidido("pergunta (b)", teste_b, {"teste t": 0, "qui-quadrado": 1}, 1, unidade="")'''),
            campos("B4: a resposta", [("b4", "Escreva o resultado de cada teste numa frase, com a diferença. Ser grande causa lucro?")]),
            md("## B5. A reta\n\nNas companhias de energia elétrica, o lucro acompanha a receita? A reta foi ajustada em bilhões de reais. Preveja o lucro de uma companhia com receita de R\\$ 10 bilhões."),
            decisao("B5: quando a previsão merece confiança?", [("faixa_b5", "Usaria esta reta para uma companhia de energia com receita de...", ["R$ 10 bilhões", "R$ 200 bilhões"])]),
            code('''
e = cvm[cvm["setor"] == ENERGIA]; r = stats.linregress(e["receita_bi"], e["lucro_bi"]); x = np.array([e["receita_bi"].min(), e["receita_bi"].max()])
fig, ax = plt.subplots(figsize=(9, 3.8)); ax.scatter(e["receita_bi"], e["lucro_bi"], color=AZUL, s=50); ax.plot(x, r.intercept + r.slope * x, color=VERDE, lw=3)
ax.set_xlabel("receita (R$ bilhões)"); ax.set_ylabel("lucro (R$ bilhões)"); plt.show()
print(f"lucro = {br(r.intercept, 2)} + {br(r.slope, 2)} × receita    R² = {br(r.rvalue ** 2, 2)}    {len(e)} companhias, com receita de {br(x[0], 1)} a {br(x[1], 1)}")
print(f"receita de 10: lucro previsto de {br(r.intercept + 10 * r.slope, 2)} bilhões")
print()
decidido("a receita está na faixa observada (1 = sim)", faixa_b5, {"R$ 10 bilhões": 1, "R$ 200 bilhões": 0}, 1, unidade="")'''),
            campos("B5: a resposta", [("b5", "Leia a inclinação e o R² em linguagem comum e escreva a previsão.")]),
            md("""## B6. A leitura crítica

Um relatório traz este parágrafo:

> "Ter lucro é mais comum entre as companhias maiores (p < 0,001). Portanto, crescer aumenta a chance de lucro. Como o valor-p é muito pequeno, o efeito é muito grande. O resultado vale para todas as empresas do Brasil."

Use os números da questão B4."""),
            decisao("B6: quantas frases do parágrafo prometem mais do que os dados permitem?", [("erros_b6", "Das quatro frases", ["uma", "duas", "três", "quatro"])]),
            code('''
decidido("frases com problema", erros_b6, {"uma": 1, "duas": 2, "três": 3, "quatro": 4}, 3, unidade="")'''),
            campos("B6: a resposta", [("b6", "Diga o erro de cada frase e reescreva o parágrafo.")])]
    return cel + entrega(["nome", "matricula"] + [f"b{i}" for i in range(1, 7)] + ["ia_pedido"])


if __name__ == "__main__":
    onde = {"av1": (6, "capitulo-06/av1", av1), "av2": (10, "capitulo-10/av2", av2), "av3": (14, "capitulo-14/av3", av3), "prova": (14, "capitulo-14/prova-final", prova)}
    for nome in sys.argv[1:] or onde:
        numero, arquivo, monta = onde[nome]
        gerar(numero, monta(), nome=arquivo)

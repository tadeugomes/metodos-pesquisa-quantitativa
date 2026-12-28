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
    """Confere o número resultante da opção escolhida."""
    if escolha not in opcoes:
        print(f"  [--] {descricao}: escolha uma opção na lista e execute novamente")
    else:
        conferir(descricao, opcoes[escolha], esperado, **modo)
'''
CVM = {"cvm": "cvm_receita_2024.csv"}


def capa(titulo, sobre, partes, regras):
    linhas = "\n".join(f"| {a} | {b} | {c} |" for a, b, c in partes)
    itens = "\n".join(f"{i}. {r}" for i, r in enumerate(regras, 1))
    return [md(f"# {titulo}\n\n{sobre}\n\n| Parte | Conteúdo | Pontos |\n|---|---|---|\n{linhas}\n\n**Instruções**\n\n{itens}"),
            campos("Identificação", [("nome", "Nome completo"), ("matricula", "Matrícula")]),
            md("## Preparação\n\nExecute as duas células, sem alterar o conteúdo."), UTIL]


def questao(rotulo, texto, variavel, titulo_campo="Resposta", pedido="Escreva em duas ou três frases."):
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

Se você usou um assistente de IA, preencha os campos. Se não usou, escreva "não usei". O registro não reduz a nota. A omissão é falta de integridade acadêmica."""),
            campos("Registro do uso de IA", [("ia_pedido", "Pedido enviado ao assistente:"), ("ia_conferi", "Procedimento de verificação da resposta:"), ("ia_mudei", "Alterações feitas na resposta:")])]


def entrega(nomes):
    lista = ", ".join(f'"{n}"' for n in nomes)
    return REGISTRO + [md("""## Verificação antes da entrega

1. No menu **Ambiente de execução**, escolha **Executar tudo**.
2. Verifique se a célula abaixo responde `Registro completo.`
3. Compartilhe o link do notebook."""), code(f"conferir_registro({lista})")]


# ------------------------------------------------------------------ AV1
def av1():
    cel = capa("Avaliação 1: análise descritiva", "A avaliação reúne os capítulos 1 a 5, sobre porcentagem, tipos de variável, medidas de tendência central, dispersão e forma da distribuição.",
               [("A. Conceitos", "Cinco questões curtas, sem cálculo", 35), ("B. Prática", "Descrição do lucro das companhias abertas", 35), ("Projeto", "Primeira entrega do projeto", 30)],
               ["A consulta é livre, inclusive a um assistente de IA, com registro no fim.", "A avaliação não exige programação. Escolha a opção, execute a célula e escreva a resposta.",
                "A nota considera a justificativa e a frase. Os números são calculados pelo notebook."])
    cel.append(preparar(CVM, DESENHO))
    cel.append(md("# Parte A: conceitos\n\nCada questão vale sete pontos."))
    A = [("A1. Tipos de variável", "Um banco registra três variáveis de cada cliente, que são (a) o bairro, (b) a faixa de renda (até 2, de 2 a 5, mais de 5 salários) e (c) o valor da última compra, em reais. Qual é o tipo de cada variável? Em qual delas o cálculo da média é adequado?"),
         ("A2. Dispersão das vendas de duas equipes", "Duas equipes vendem em média R\\$ 50 mil por mês. O desvio padrão é de R\\$ 3 mil na primeira e de R\\$ 20 mil na segunda. Como essa diferença afeta a definição da meta?"),
         ("A3. Comparação de variáveis com unidades diferentes", "O preço da gasolina tem desvio de R\\$ 0,37 por litro. O salário tem desvio de R\\$ 900. É possível afirmar que o salário varia mais? Que medida você calcularia?"),
         ("A4. Distribuição com dois picos", "O histograma do tempo de atendimento tem dois picos, um em 5 e outro em 20 minutos. A média é de 12 minutos. Que verificação é necessária antes de escrever \"o atendimento leva 12 minutos\"?"),
         ("A5. Diferença entre porcentagens", "A proporção de entregas atrasadas passou de 4% para 6%. O relatório afirma que \"os atrasos subiram 2%\". Qual é o erro? Escreva a frase correta.")]
    for i, (t, q) in enumerate(A, 1):
        cel += questao(t, q, f"a{i}")
    cel.append(md("""# Parte B: lucro das companhias abertas

A base reúne 449 companhias abertas, com o lucro de 2024 (CVM). O lucro negativo corresponde a **prejuízo**. No livro, a variável descrita foi a receita. Nesta avaliação, a variável é o lucro. Cada questão vale sete pontos."""))
    cel += [md("### B1. Denominador da porcentagem\n\nQue proporção das companhias de comércio teve prejuízo?"),
            decisao("B1: escolha do denominador", [("total_b1", "As companhias de comércio com prejuízo, divididas por...", ["todas as companhias", "as companhias com prejuízo", "as companhias de comércio"])]),
            code('''
cvm["lucro_mi"] = cvm["lucro_bi"] * 1000          # em milhões de reais
comercio = cvm[cvm["setor"] == "Comércio (Atacado e Varejo)"]
em_cima = (comercio["lucro_mi"] < 0).sum()
totais = {"todas as companhias": len(cvm), "as companhias com prejuízo": (cvm["lucro_mi"] < 0).sum(), "as companhias de comércio": len(comercio)}
for nome, total in totais.items():
    print(f"{em_cima} de {total:>3} ({nome}): {br(100 * em_cima / total, 1)}%")
print()
decidido("a sua escolha", total_b1, {k: 100 * em_cima / t for k, t in totais.items()}, 30.8, tolerancia=0.05)'''),
            campos("B1: frase", [("b1", "Escreva a frase, com a contagem, o total, o ano e a fonte.")]),
            md("### B2. Medida de tendência central\n\nQual medida descreve o lucro típico de uma companhia?"),
            decisao("B2: escolha da medida", [("medida_b2", "O lucro típico é...", ["a média", "a mediana"])]),
            code('''
lucro = cvm["lucro_mi"]
centro = {"a média": lucro.mean(), "a mediana": lucro.median()}
print(f"média   R$ {br(centro['a média'], 1)} milhões")
print(f"mediana R$ {br(centro['a mediana'], 1)} milhões")
print(f"companhias com lucro menor que a média: {br(100 * (lucro < lucro.mean()).mean(), 0)}%")
print()
decidido("a sua escolha", medida_b2, centro, 95.2, tolerancia=0.05, unidade=" mi")'''),
            campos("B2: justificativa", [("b2", "Justifique a escolha da medida com os números da saída.")]),
            md("### B3. Dispersão\n\nO lucro das companhias de energia e o das companhias de construção variam na mesma proporção?"),
            code('''
nomes = {"Energia Elétrica": "energia", "Construção Civil, Mat. Constr. e Decoração": "construção"}
quadro = cvm[cvm["setor"].isin(nomes)].assign(setor=lambda d: d["setor"].map(nomes)).groupby("setor")["lucro_mi"].agg(
    companhias="size", media="mean", desvio=lambda v: v.std(ddof=0))
quadro["cv_%"] = 100 * quadro["desvio"] / quadro["media"]
print(quadro.round(1).to_string())
print()
conferir("CV da energia", quadro.loc["energia", "cv_%"], 125.5, tolerancia=0.1); conferir("CV da construção", quadro.loc["construção", "cv_%"], 257.9, tolerancia=0.1)'''),
            campos("B3: comparação", [("b3", "Em qual setor o desvio padrão em reais é maior? E em proporção da média? Interprete o resultado.")]),
            md("### B4. Forma da distribuição\n\nO histograma mostra as companhias com lucro entre −2 e 4 bilhões de reais. As demais ficam fora do gráfico, para que a parte central seja visível."),
            code('''
fig, ax = plt.subplots(figsize=(10, 3.8))
ax.hist(lucro, bins=np.arange(-2000, 4001, 200), color=AZUL, edgecolor="white")
ax.axvline(lucro.mean(), color=VERDE, lw=3, label="média"); ax.axvline(lucro.median(), color=VIOLETA, lw=3, ls="--", label="mediana")
ax.set_xlabel("lucro de 2024 (R$ milhões). Fonte: CVM"); ax.set_ylabel("companhias"); ax.legend(); plt.show()
q1, q3 = lucro.quantile([.25, .75])
print(f"fora do gráfico: {((lucro < -2000) | (lucro > 4000)).sum()} companhias, de {br(lucro.min())} a {br(lucro.max())} milhões")
print(f"quartis: {br(q1, 1)}  |  {br(lucro.median(), 1)}  |  {br(q3, 1)}")'''),
            campos("B4: interpretação", [("b4", "Entre que valores está a metade central das companhias? Que companhias estão nas duas caudas?")]),
            md("### B5. Decisão de gestão\n\nUma companhia lucrou R\\$ 500 milhões em 2024. O diretor afirma: \"ficamos abaixo da média do mercado, foi um ano ruim\"."),
            code('''
print(f"lucro de 500 milhões: maior que o de {br(100 * (lucro < 500).mean(), 0)}% das companhias")
print()
conferir("companhias abaixo de 500 milhões", 100 * (lucro < 500).mean(), 75, tolerancia=0.6)'''),
            campos("B5: resposta ao diretor", [("b5", "A conclusão do diretor está correta? Responda com um número e a medida usada.")]),
            md("# Projeto: primeira entrega\n\nUse as respostas da seção \"Aplicação no projeto\" dos capítulos. Cada item vale cinco pontos."),
            campos("Itens do projeto", [("p1", "1. **Problema:** pergunta que os dados possam responder, com lugar e período."),
                                     ("p2", "2. **Objetivo geral:** frase iniciada por verbo no infinitivo."),
                                     ("p3", "3. **Fonte:** instituição responsável, ano, unidade registrada em cada linha e endereço."),
                                     ("p4", "4. **Variáveis:** duas ou três, com o tipo de cada uma e a medida de tendência central adequada."),
                                     ("p5", "5. **Hipótese:** resposta provisória ao problema, que os dados possam contrariar.")]),
            md("**6. Leitura da base.** Escreva o endereço do arquivo da sua base, ou o nome do arquivo enviado ao Colab, e execute a célula."),
            code('''
#@title Base do projeto { display-mode: "form" }
endereco = "" #@param {type:"string"}
separador = "," #@param [",", ";"]
if endereco:
    minha_base = pd.read_csv(endereco, sep=separador)
    print(minha_base.shape[0], "linhas e", minha_base.shape[1], "colunas"); print(minha_base.head(3).to_string())
else:
    print("escreva o endereço da base e execute novamente")''')]
    return cel + entrega(["nome", "matricula"] + [f"a{i}" for i in range(1, 6)] + [f"b{i}" for i in range(1, 6)] + [f"p{i}" for i in range(1, 6)] + ["endereco", "ia_pedido"])


# ------------------------------------------------------------------ AV2
def av2():
    cel = capa("Avaliação 2: da amostra à população", "A avaliação reúne os capítulos 1 a 9, sobre descrição de dados, planejamento de amostra e margem de erro.\n\n**Caso:** uma locadora de veículos precisa estimar o preço do etanol no Maranhão com visitas a poucos postos.",
               [("1. Descrição", "Descrição dos 148 postos da lista", 40), ("2. Planejamento", "Escolha da técnica e do tamanho da amostra", 35), ("3. Sorteio e estimativa", "Sorteio da amostra e cálculo da margem de erro", 25)],
               ["A consulta é livre, inclusive a um assistente de IA, com registro no fim.", "A avaliação não exige programação. Escolha a opção, execute a célula e escreva a resposta.", "A nota considera a decisão justificada e a frase."])
    cel.append(preparar({"postos": "gasolina_etanol_148_postos.csv"}, DESENHO + '''
postos["grupo"] = np.where(postos["municipio"].isin(["SAO LUIS", "SAO JOSE DE RIBAMAR"]), "Ilha", "Interior")
etanol = postos["etanol"].to_numpy(); N = len(etanol)
'''))
    cel += [md("# Parte 1: descrição\n\nCada linha é um posto que vende etanol, com o preço médio de 2025 (ANP). São 148 postos em 11 cidades."),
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
            campos("1. Descrição", [("q1", "1a. Descreva o preço do etanol com o número de casos, a medida de tendência central, a dispersão, a forma e a fonte. (15 pontos)"),
                                  ("q2", "1b. Um posto da Ilha cobra R$ 4,95. Pelo escore z calculado no grupo da Ilha, o preço é comum? Apresente o cálculo. (15 pontos)"),
                                  ("q8", "1c. A locadora pretende usar um único preço de referência para todo o Maranhão. A média de todos os postos é adequada? Justifique. (10 pontos)")]),
            md("# Parte 2: planejamento\n\n### Técnica de amostragem\n\nSuponha que os preços ainda não sejam conhecidos. A locadora dispõe somente do cadastro com o nome e a cidade dos 148 postos."),
            decisao("2a. Escolha da técnica", [("tecnica", "Técnica adequada para representar a Ilha e o interior com poucas visitas:", ["os postos mais próximos do escritório", "sorteio simples", "sorteio estratificado por região"])]),
            code('''
N_AMOSTRA = 30
acaso = np.random.default_rng(10)
ilha, interior = (postos.loc[postos["grupo"] == g, "etanol"].to_numpy() for g in ("Ilha", "Interior"))
n_ilha = round(N_AMOSTRA * len(ilha) / N)
modos = {
    "os postos mais próximos do escritório": lambda: acaso.choice(ilha, N_AMOSTRA, replace=False).mean(),
    "sorteio simples": lambda: acaso.choice(etanol, N_AMOSTRA, replace=False).mean(),
    "sorteio estratificado por região": lambda: (len(ilha) * acaso.choice(ilha, n_ilha, replace=False).mean()
                                                 + len(interior) * acaso.choice(interior, N_AMOSTRA - n_ilha, replace=False).mean()) / N}
print("mil pesquisas de 30 postos, com o escritório na Ilha (média da população: R$", br(etanol.mean(), 2) + ")")
for nome, sorteia in modos.items():
    m = np.array([sorteia() for _ in range(1_000)])
    print(f"  {nome:36s} média das pesquisas {br(m.mean(), 2)}   distância típica {br(100 * np.sqrt(((m - etanol.mean()) ** 2).mean()), 1)} centavos")
print("a sua escolha:", tecnica)'''),
            campos("2a. Justificativa", [("q3", "Justifique a técnica escolhida. Qual das três tem viés, e qual é a causa? (15 pontos)")]),
            md("### Tamanho da amostra\n\nA locadora também precisa estimar a **proporção de clientes** que abasteceria com etanol. São 12 mil clientes. A margem de erro aceita é de 5 pontos percentuais, com 95% de confiança."),
            decisao("2b. Tamanho da amostra", [("clientes", "Número de clientes a sortear:", ["97", "385", "1.537", "12.000"])]),
            code('''
print("n = (1,96 ÷ margem)² × 0,25")
tamanhos = {}
for margem in (10, 5, 2.5):
    tamanhos[margem] = int(np.ceil((196 / margem) ** 2 * .25 - 1e-9))
    print(f"  margem de {br(margem, 1):>4} pontos: {br(tamanhos[margem])} clientes")
print()
decidido("a sua escolha", clientes, {"97": 97, "385": 385, "1.537": 1537, "12.000": 12000}, tamanhos[5], unidade=" clientes")'''),
            campos("2b e 2c. Justificativa", [("q4", "2b. Escreva a frase do plano com o número de clientes, o cadastro usado, a margem e a confiança. (10 pontos)"),
                                           ("q5", "2c. O gerente solicita metade da margem. Qual é o efeito sobre o número de clientes? O custo adicional se justifica? (10 pontos)")]),
            md("# Parte 3: sorteio e estimativa\n\nDefina a semente do sorteio, como os quatro últimos números da matrícula. A mesma semente resulta sempre na mesma amostra."),
            code('''
#@title 3. Sorteio de 30 postos { display-mode: "form" }
semente = 2026 #@param {type:"integer"}
amostra = np.random.default_rng(semente).choice(etanol, 30, replace=False)
media, s = amostra.mean(), amostra.std(ddof=1); ep = s / np.sqrt(30)
print(f"semente {semente}: média {br(media, 2)}   desvio {br(s, 2)}")
print(f"erro padrão: {br(s, 2)} ÷ √30 = {br(ep, 3)}")
print(f"margem, com 95% de confiança: 2 × {br(ep, 3)} = {br(2 * ep, 2)}")
print(f"intervalo: de {br(media - 2 * ep, 2)} a {br(media + 2 * ep, 2)}")'''),
            campos("3. Estimativa", [("q6", "3a. Escreva a frase do relatório com a estimativa, a margem, a confiança, o número de postos, a técnica e a semente. (15 pontos)"),
                                       ("q7", "3b. Um colega usou outra semente e obteve outra estimativa. Houve erro de cálculo em uma das duas? Explique. (10 pontos)")])]
    return cel + entrega(["nome", "matricula"] + [f"q{i}" for i in range(1, 9)] + ["ia_pedido"])


# ------------------------------------------------------------------ AV3
def av3():
    return [md("""# Avaliação 3: relatório do projeto

Este notebook traz um relatório completo de exemplo, sobre o preço da gasolina no Maranhão. Leia o exemplo e execute as células. Depois, siga estas etapas:

1. Substitua os valores da configuração pelos da sua base.
2. No menu **Ambiente de execução**, escolha **Executar tudo**.
3. Reescreva os textos marcados com ✏️, com os números da sua análise.

| Componente | Critérios de avaliação | Pontos |
|---|---|---|
| **Relatório** | Introdução, método, os quatro elementos dos resultados e limites | 50 |
| **Notebook** | Execução completa, sem erro, com a sua base | 25 |
| **Apresentação** | Cinco blocos em um slide | 25 |"""),
            campos("Identificação", [("nome", "Nome completo"), ("matricula", "Matrícula"), ("titulo", "Título do trabalho")]),
            md("""## Configuração do relatório

| Campo | Conteúdo |
|---|---|
| `ARQUIVO` | Endereço do arquivo da base, ou nome do arquivo enviado ao Colab |
| `MEDIDA` | Coluna da variável quantitativa que o problema de pesquisa procura explicar |
| `GRUPO` | Coluna com as categorias a comparar |
| `OUTRA` | Coluna de uma segunda variável quantitativa, para a reta de regressão. Use `""` se não houver |
| `UNIDADE` e `FONTE` | Unidade de medida e fonte indicadas nas tabelas e figuras |

Os nomes das colunas devem ser idênticos aos da base. Em caso de erro, a próxima célula mostra a lista de colunas disponíveis."""),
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
#@title Leitura da base (execute sem alterar o conteúdo) { display-mode: "form" }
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
    # os 236 postos com gasolina, dos quais 148 também têm preço de etanol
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
    raise SystemExit(f"Coluna não encontrada: {faltam}. As colunas da base são: {list(base.columns)}")
lidas = len(base)
dados = base.dropna(subset=[MEDIDA, GRUPO]).copy()
contagem = dados[GRUPO].value_counts()
if len(contagem) > 6:
    print(f"A coluna {GRUPO} tem {len(contagem)} grupos. O relatório usa somente os 5 maiores. Registre essa decisão no método.")
    dados = dados[dados[GRUPO].isin(contagem.index[:5])]
    lidas = len(dados)
grupos = dados[GRUPO].value_counts().index.tolist()
print(f"{lidas} linhas lidas, {lidas - len(dados)} sem valor em {MEDIDA} ou {GRUPO}, {len(dados)} casos no relatório")
print("grupos:", grupos)'''),
            md("""# 1. Introdução ✏️

*Apresente o problema de gestão, a pergunta de pesquisa e a hipótese em um ou dois parágrafos.*

Uma empresa de transporte abastece a frota em várias cidades do Maranhão e paga preços diferentes pelo mesmo litro. O problema de pesquisa deste relatório é o seguinte: o preço da gasolina em 2025 foi diferente entre a Ilha de São Luís e o interior do estado? A hipótese é que o preço seja maior no interior, mais distante do porto que recebe o combustível.

# 2. Método ✏️

*Informe a fonte, os casos, as variáveis, o delineamento, os testes e os casos excluídos, com o motivo.*

Os dados são da Série Histórica de Preços de Combustíveis (ANP, 2025). Cada caso é um posto, com a média do preço da gasolina comum nas coletas do ano. A base reúne os postos pesquisados pela ANP em 11 cidades, sem sorteio entre todos os postos do estado. A pesquisa é quantitativa, com dados secundários e delineamento correlacional, porque compara grupos já existentes. A diferença entre as médias foi avaliada pelo teste *t* de Welch, com nível de significância de 5%."""),
            md("# 3. Resultados\n\n## Elemento 1: tabela descritiva"),
            code('''
tabela = dados.groupby(GRUPO)[MEDIDA].agg(casos="size", media="mean", mediana="median", desvio="std").loc[grupos]
tabela.loc["Todos"] = [len(dados), dados[MEDIDA].mean(), dados[MEDIDA].median(), dados[MEDIDA].std()]
tabela["casos"] = tabela["casos"].astype(int)
print(f"Tabela 1. {MEDIDA} por {GRUPO}, em {UNIDADE}")
print(tabela.round(2).to_string())
print("Fonte:", FONTE)'''),
            md("""✏️ *Descreva a tabela com o número de casos, a medida de tendência central e a dispersão.*

A Tabela 1 traz 236 postos, dos quais 131 estão na Ilha e 105, no interior. O preço médio é de R\\$ 5,70 na Ilha e de R\\$ 6,31 no interior. A dispersão também é maior no interior, com desvio padrão de R\\$ 0,30, contra R\\$ 0,12 na Ilha.

## Elemento 2: figura da distribuição"""),
            code('''
fig, ax = plt.subplots(figsize=(10, 4))
faixas = np.histogram_bin_edges(dados[MEDIDA], bins=22)
for g, cor in zip(grupos, CORES):
    ax.hist(dados.loc[dados[GRUPO] == g, MEDIDA], bins=faixas, color=cor, alpha=.75, edgecolor="white", label=f"{g} ({(dados[GRUPO] == g).sum()})")
ax.set_xlabel(f"{MEDIDA} ({UNIDADE})"); ax.set_ylabel("casos"); ax.legend(title=GRUPO)
plt.tight_layout(); plt.show()
print(f"Figura 1. {MEDIDA} por {GRUPO}. Fonte: {FONTE}")'''),
            md("""✏️ *Descreva a forma da distribuição e a posição dos grupos no gráfico.*

A Figura 1 mostra dois picos, com pouca sobreposição entre os grupos. A maior parte dos postos da Ilha cobra menos que a maior parte dos postos do interior.

## Elemento 3: teste de hipóteses

Com dois grupos, a célula faz o teste *t*. Com três ou mais, faz a análise de variância (capítulo 16)."""),
            code('''
partes = [dados.loc[dados[GRUPO] == g, MEDIDA] for g in grupos]
if len(grupos) == 2:
    r = stats.ttest_ind(*partes, equal_var=False); ic = r.confidence_interval(.95)
    print(f"diferença ({grupos[0]} menos {grupos[1]}): {br(partes[0].mean() - partes[1].mean())} {UNIDADE}")
    print(f"intervalo de 95%: de {br(ic.low)} a {br(ic.high)}")
    print(f"t = {br(r.statistic)}, gl = {br(r.df, 0)} e {valor_p(r.pvalue)}")
elif len(grupos) > 2:
    r = stats.f_oneway(*partes)
    print(f"{len(grupos)} grupos: F = {br(r.statistic)} e {valor_p(r.pvalue)}")
else:
    print("A coluna tem um único grupo, e a comparação não é possível.")
if min(len(p) for p in partes) < 15:
    print("Atenção: um dos grupos tem menos de 15 casos, o que reduz a confiabilidade do teste.")'''),
            md("""✏️ *Escreva a frase com o tamanho da diferença, os grupos, o intervalo de confiança e o teste.*

O litro custa em média R\\$ 0,61 a mais no interior (intervalo de 95% de R\\$ 0,55 a R\\$ 0,67, com *t* = 19,44 e *p* < 0,001). Em um tanque de 50 litros, a diferença é de cerca de R\\$ 30.

### Relação com uma segunda variável quantitativa"""),
            code('''
if OUTRA:
    par = dados[[MEDIDA, OUTRA]].dropna(); r = stats.linregress(par[MEDIDA], par[OUTRA])
    fig, ax = plt.subplots(figsize=(9, 4)); x = np.array([par[MEDIDA].min(), par[MEDIDA].max()])
    ax.scatter(par[MEDIDA], par[OUTRA], color=CORES[0], alpha=.6); ax.plot(x, r.intercept + r.slope * x, color=CORES[2], lw=3)
    ax.set_xlabel(MEDIDA); ax.set_ylabel(OUTRA); plt.tight_layout(); plt.show()
    print(f"Figura 2. {OUTRA} e {MEDIDA}, {len(par)} casos. Fonte: {FONTE}")
    print(f"{OUTRA} = {br(r.intercept)} {'+' if r.slope >= 0 else '−'} {br(abs(r.slope))} × {MEDIDA}, com r = {br(r.rvalue)} e R² = {br(r.rvalue ** 2)}")
    print(f"a reta vale entre {br(x[0])} e {br(x[1])}")
else:
    print("Análise sem segunda variável quantitativa.")'''),
            md("""✏️ *Interprete a inclinação da reta e o R² nas unidades dos dados.*

Nos 148 postos que também vendem etanol, cada real a mais na gasolina acompanha R\\$ 0,67 a mais no etanol (R² = 0,72).

## Elemento 4: limites da conclusão ✏️

Os postos não foram sorteados entre todos os do estado, e o resultado se aplica aos postos pesquisados. Os dados também não separam os efeitos do frete, da concorrência e da escala. Por isso, a distância do porto permanece como uma explicação possível, sem comprovação.

# 4. Conclusão ✏️

*Responda ao problema de pesquisa e indique a decisão de gestão que o resultado sustenta.*

Entre os postos pesquisados, a gasolina é mais cara no interior, e a diferença de R\\$ 0,61 por litro aumenta o custo da frota. Recomenda-se abastecer os veículos na Ilha antes das viagens e negociar o preço nas cidades do interior com maior volume de abastecimento.

# 5. Referências ✏️

AGÊNCIA NACIONAL DO PETRÓLEO, GÁS NATURAL E BIOCOMBUSTÍVEIS (ANP). **Série histórica de preços de combustíveis**. Brasília, DF: ANP, 2025. Disponível em: <https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis>. Acesso em: 28 set. 2026.

# Slide da apresentação ✏️

| Bloco | Exemplo | Seu trabalho |
|---|---|---|
| 1. Problema | Onde a frota deve abastecer? | |
| 2. Dados | ANP, 236 postos, 2025 | |
| 3. Resultado | R$ 0,61 a mais por litro no interior | |
| 4. Limite | Os dados não identificam a causa da diferença | |
| 5. Decisão | Abastecer na Ilha antes das viagens | |""")] + REGISTRO + [md("""## Verificação antes da entrega

1. A opção **Executar tudo** termina sem erro, com a sua base.
2. Cada número do texto aparece na saída de uma célula.
3. Tabela e figuras têm número, título, unidade e fonte, e o texto cita cada uma.
4. As frases usam verbo de causa somente quando os grupos foram formados por sorteio.
5. Todos os textos do exemplo foram substituídos.""")]


# ------------------------------------------------------------------ Prova final
def prova():
    cel = capa("Prova final, Parte B: prática", "A prova tem seis questões sobre 449 companhias abertas, com a receita e o lucro de 2024 (CVM). A Parte A, conceitual, é aplicada em separado, sem consulta.",
               [("B1 a B6", "Escolha, execução, conferência e resposta escrita em cada questão", "60 (10 cada)")],
               ["A consulta é permitida, inclusive a um assistente de IA, com registro no fim.", "Escolha na lista, execute a célula seguinte e leia a conferência. O sinal `[X ]` indica que a escolha deve ser revista.",
                "Em cada questão, a decisão vale 4 pontos e a resposta escrita, 6 pontos."])
    cel.append(preparar(CVM, DESENHO + '''
cvm["prejuizo"] = cvm["lucro_bi"] < 0
CONSTRUCAO, ENERGIA = "Construção Civil, Mat. Constr. e Decoração", "Energia Elétrica"
'''))
    cel += [md("## B1. Denominador da porcentagem\n\nEntre as companhias que tiveram prejuízo, que proporção é da construção civil?"),
            decisao("B1: escolha do denominador", [("total_b1", "As companhias da construção com prejuízo, divididas por...", ["as companhias da construção", "as companhias com prejuízo", "todas as companhias"])]),
            code('''
construcao = cvm[cvm["setor"] == CONSTRUCAO]; em_cima = construcao["prejuizo"].sum()
totais = {"as companhias da construção": len(construcao), "as companhias com prejuízo": cvm["prejuizo"].sum(), "todas as companhias": len(cvm)}
for nome, total in totais.items():
    print(f"{em_cima} de {total:>3} ({nome}): {br(100 * em_cima / total, 1)}%")
print()
decidido("a sua escolha", total_b1, {k: 100 * em_cima / t for k, t in totais.items()}, 9.2, tolerancia=0.05)'''),
            campos("B1: resposta", [("b1", "Escreva a frase. Ela permite concluir que a construção é um setor de risco? Justifique.")]),
            md("## B2. Medidas descritivas\n\nDescreva a receita típica do setor de energia elétrica com uma medida de tendência central e uma de dispersão."),
            decisao("B2: escolha das medidas", [("centro_b2", "Medida de tendência central", ["média", "mediana"]), ("espalha_b2", "Medida de dispersão", ["desvio padrão", "quartis"])]),
            code('''
energia = cvm.loc[cvm["setor"] == ENERGIA, "receita_bi"]; q1, q3 = energia.quantile([.25, .75])
fig, ax = plt.subplots(figsize=(10, 3.4)); ax.hist(energia, bins=18, color=AZUL, edgecolor="white")
ax.set_xlabel("receita de 2024 (R$ bilhões). Fonte: CVM"); ax.set_ylabel("companhias"); plt.show()
print(f"{len(energia)} companhias   média {br(energia.mean(), 1)}   mediana {br(energia.median(), 1)}   desvio padrão {br(energia.std(ddof=0), 1)}   quartis {br(q1, 1)} e {br(q3, 1)}")
print()
decidido("tendência central", centro_b2, {"média": energia.mean(), "mediana": energia.median()}, 4.3, tolerancia=0.05, unidade=" bi")
decidido("dispersão (1º quartil ou desvio padrão)", espalha_b2, {"desvio padrão": energia.std(ddof=0), "quartis": q1}, 0.6, tolerancia=0.05, unidade=" bi")'''),
            campos("B2: resposta", [("b2", "Escreva a frase com as duas medidas e indique a característica do gráfico que justifica a escolha.")]),
            md("## B3. Amostra e margem de erro\n\nUm analista sorteou 100 das 449 companhias para estimar a proporção com prejuízo e calculou a margem com 95% de confiança."),
            decisao("B3: tamanho da amostra para metade da margem", [("n_b3", "Em uma população muito grande, a redução da margem pela metade exige sortear:", ["150", "200", "400"])]),
            code('''
amostra = cvm.sample(100, random_state=2026); p = amostra["prejuizo"].mean(); ep = np.sqrt(p * (1 - p) / 100)
print(f"na amostra: {br(100 * p, 0)}% com prejuízo   erro padrão {br(100 * ep, 1)} pontos   margem {br(200 * ep, 1)} pontos")
print(f"intervalo de 95%: de {br(100 * (p - 2 * ep), 0)}% a {br(100 * (p + 2 * ep), 0)}%      nas 449: {br(100 * cvm['prejuizo'].mean(), 0)}%")
print()
decidido("a margem com a sua escolha", n_b3, {str(n): 200 * np.sqrt(p * (1 - p) / n) for n in (150, 200, 400)}, 100 * ep, tolerancia=0.05, unidade=" pontos")'''),
            campos("B3: resposta", [("b3", "Escreva a frase da estimativa, com a margem. O intervalo contém a proporção das 449 companhias?")]),
            md("## B4. Escolha do teste\n\nEscolha o teste adequado a cada pergunta.\n\n- **(a)** A receita média difere entre as companhias com lucro e as companhias com prejuízo?\n- **(b)** A proporção com prejuízo difere entre as companhias maiores e as menores?"),
            decisao("B4: teste adequado a cada pergunta", [("teste_a", "Pergunta (a)", ["teste t", "qui-quadrado"]), ("teste_b", "Pergunta (b)", ["teste t", "qui-quadrado"])]),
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
            campos("B4: resposta", [("b4", "Escreva o resultado de cada teste em uma frase, com a diferença. Os dados permitem afirmar que o porte causa o lucro?")]),
            md("## B5. Reta de regressão\n\nA reta relaciona o lucro à receita das companhias de energia elétrica, em bilhões de reais. Estime o lucro de uma companhia com receita de R\\$ 10 bilhões."),
            decisao("B5: faixa de uso da reta", [("faixa_b5", "A reta pode ser usada para uma companhia de energia com receita de:", ["R$ 10 bilhões", "R$ 200 bilhões"])]),
            code('''
e = cvm[cvm["setor"] == ENERGIA]; r = stats.linregress(e["receita_bi"], e["lucro_bi"]); x = np.array([e["receita_bi"].min(), e["receita_bi"].max()])
fig, ax = plt.subplots(figsize=(9, 3.8)); ax.scatter(e["receita_bi"], e["lucro_bi"], color=AZUL, s=50); ax.plot(x, r.intercept + r.slope * x, color=VERDE, lw=3)
ax.set_xlabel("receita (R$ bilhões)"); ax.set_ylabel("lucro (R$ bilhões)"); plt.show()
print(f"lucro = {br(r.intercept, 2)} + {br(r.slope, 2)} × receita    R² = {br(r.rvalue ** 2, 2)}    {len(e)} companhias, com receita de {br(x[0], 1)} a {br(x[1], 1)}")
print(f"receita de 10: lucro previsto de {br(r.intercept + 10 * r.slope, 2)} bilhões")
print()
decidido("a receita está na faixa observada (1 = sim)", faixa_b5, {"R$ 10 bilhões": 1, "R$ 200 bilhões": 0}, 1, unidade="")'''),
            campos("B5: resposta", [("b5", "Interprete a inclinação e o R² nas unidades dos dados e escreva a previsão.")]),
            md("""## B6. Leitura crítica de um relatório

Um relatório traz este parágrafo:

> "Ter lucro é mais comum entre as companhias maiores (p < 0,001). Por isso, crescer aumenta a chance de lucro. Como o valor-p é muito pequeno, o efeito é muito grande. O resultado vale para todas as empresas do Brasil."

Use os números da questão B4 na resposta."""),
            decisao("B6: número de frases com conclusão não sustentada pelos dados", [("erros_b6", "Entre as quatro frases", ["uma", "duas", "três", "quatro"])]),
            code('''
decidido("frases com problema", erros_b6, {"uma": 1, "duas": 2, "três": 3, "quatro": 4}, 3, unidade="")'''),
            campos("B6: resposta", [("b6", "Identifique o erro de cada frase incorreta e reescreva o parágrafo.")])]
    return cel + entrega(["nome", "matricula"] + [f"b{i}" for i in range(1, 7)] + ["ia_pedido"])


if __name__ == "__main__":
    onde = {"av1": (6, "capitulo-06/av1", av1), "av2": (10, "capitulo-10/av2", av2), "av3": (14, "capitulo-14/av3", av3), "prova": (14, "capitulo-14/prova-final", prova)}
    for nome in sys.argv[1:] or onde:
        numero, arquivo, monta = onde[nome]
        gerar(numero, monta(), nome=arquivo)

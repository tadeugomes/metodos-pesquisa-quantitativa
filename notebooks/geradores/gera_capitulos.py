# -*- coding: utf-8 -*-
"""Gera os notebooks das atividades do livro (o do capitulo 4 tem gerador proprio).

Uso: python notebooks/geradores/gera_capitulos.py [numero ...]
Os numeros esperados sao os das paginas capitulos/atividade-NN.qmd.
"""
import sys

from livro import abertura, code, fecho, gerar, md, preparar, previsao, visto

DESENHO = '''
import matplotlib.pyplot as plt
AZUL, AMBAR, VERDE, CORAL, VIOLETA = "#2f5bea", "#8f5b00", "#0b7a5e", "#c2371d", "#6d3bd1"
'''
CEMPRE = '''
def empresas(recorte):
    """Número de empresas em cada setor e o total, da tabela 9582 do IBGE (2024)."""
    d = pd.read_csv(ORIGEM + f"cempre_{recorte}.csv").iloc[1:]
    v = pd.Series(pd.to_numeric(d["V"], errors="coerce").values, index=d["D4N"].values)
    secoes = v[[i for i in v.index if len(i) > 1 and i[1] == " "]]
    return secoes.rename(lambda i: i[2:]), v["Total"]

maranhao, total_ma = empresas("maranhao")
brasil, total_br = empresas("brasil")
'''
SETORES = ["Agricultura, pecuária, produção florestal, pesca e aquicultura", "Indústrias extrativas", "Indústrias de transformação",
           "Construção", "Transporte, armazenagem e correio", "Alojamento e alimentação", "Educação", "Saúde humana e serviços sociais"]
CIDADES = ["ACAILANDIA", "BACABAL", "BALSAS", "BARRA DO CORDA", "CODO", "IMPERATRIZ", "PINHEIRO", "PRESIDENTE DUTRA",
           "SAO JOSE DE RIBAMAR", "SAO LUIS"]
SETORES_CVM = ["Construção Civil, Mat. Constr. e Decoração", "Comércio (Atacado e Varejo)", "Energia Elétrica",
               "Serviços Transporte e Logística", "Máquinas, Equipamentos, Veículos e Peças", "Têxtil e Vestuário"]


def escolha(n, variavel, opcoes, padrao, corpo, rotulo):
    lista = ", ".join(f'"{o}"' for o in opcoes)
    return code(f'#@title Teste {n}: {rotulo} {{ display-mode: "form" }}\n{variavel} = "{padrao}" #@param [{lista}]\n\n{corpo.strip()}')


def capitulo_1():
    return abertura(1, "cálculo e redação de porcentagens", "três", [
        ("Caso", "Unidade registrada em cada linha da tabela, como uma loja ou uma empresa"),
        ("Denominador", "Total do grupo de comparação, pelo qual a contagem é dividida")]) + [
        preparar({"lojas": "rede_12_lojas.csv"}, CEMPRE),
        md("## Teste 1: contagem por porte e região\n\nCada linha da tabela é uma loja."),
        previsao(1, "Quantas das 6 lojas do interior são de porte médio?"),
        code('''
contagem = pd.crosstab(lojas["regiao"], lojas["porte"])
print(contagem.to_string())
print()
interior, capital = lojas[lojas["regiao"] == "Interior"], lojas[lojas["regiao"] == "Capital"]
medias_i, medias_c = (interior["porte"] == "média").sum(), (capital["porte"] == "média").sum()
print(f"interior: {medias_i} de {len(interior)} = {br(100 * medias_i / len(interior), 1)}%")
print(f"capital:  {medias_c} de {len(capital)} = {br(100 * medias_c / len(capital), 1)}%")
print()
conferir("lojas médias no interior", 100 * medias_i / len(interior), 100)
conferir("lojas médias na capital", 100 * medias_c / len(capital), 33.33)'''),
        visto(1, "Escreva a contagem, o total e a porcentagem de cada região."),
        md("## Teste 2: a mesma contagem com três denominadores\n\nO IBGE registrou 69.518 empresas de comércio no Maranhão em 2024. O teste altera somente o total."),
        previsao(2, "Qual total resulta na maior porcentagem: as empresas do Maranhão, as de comércio do Brasil ou todas as do Brasil?"),
        code('''
comercio = [s for s in maranhao.index if s.startswith("Comércio")][0]
em_cima = maranhao[comercio]
for nome, embaixo in [("das empresas do Maranhão", total_ma), ("do comércio do Brasil", brasil[comercio]), ("das empresas do Brasil", total_br)]:
    print(f"{br(em_cima)} de {br(embaixo):>10} = {br(100 * em_cima / embaixo, 1):>4}% {nome}")
print()
conferir("no total do Maranhão", 100 * em_cima / total_ma, 41.4, tolerancia=0.05)
conferir("no comércio do Brasil", 100 * em_cima / brasil[comercio], 2.4, tolerancia=0.05)
conferir("no total do Brasil", 100 * em_cima / total_br, 0.7, tolerancia=0.05)'''),
        visto(2, "Por que a mesma contagem resulta em três porcentagens?"),
        md("## Teste 3: participação de um setor à sua escolha\n\nEscolha o setor na lista e registre a previsão antes de executar."),
        previsao(3, "A participação do setor é maior no Maranhão ou no Brasil?"),
        escolha(3, "setor", SETORES, "Alojamento e alimentação", '''
for lugar, contagem, total in [("Maranhão", maranhao[setor], total_ma), ("Brasil", brasil[setor], total_br)]:
    print(f"{lugar:9s} {br(contagem):>10} de {br(total):>10} empresas = {br(100 * contagem / total, 2)}%")
print("Fonte: IBGE, Cadastro Central de Empresas (2024).")''', "escolha o setor"),
        visto(3, "Onde a participação é maior? Escreva as duas porcentagens.")] + fecho(
        "Em 2024, 69.518 das 168.098 empresas cadastradas no Maranhão (41,4%) eram do comércio (IBGE, 2024).",
        "Que escolha de uma empresa essa porcentagem ajudaria a orientar?", 3)


def capitulo_2():
    return abertura(2, "tipos de variável e tabela de frequência", "três", [
        ("Nominal", "Categorias sem ordem, como região e setor"), ("Ordinal", "Categorias com ordem, como o porte em faixas"),
        ("Quantitativa", "Números que admitem soma e média, como funcionários e reais"),
        ("Ponto percentual", "Unidade da diferença entre duas porcentagens")]) + [
        preparar({"lojas": "rede_12_lojas.csv", "nascimentos": "demografia_nascimentos_por_faixa.csv"}, CEMPRE),
        md("## Teste 1: soma de uma coluna de códigos\n\nA região foi registrada como 1 (capital) e 2 (interior). Em outra versão da base, os códigos são 10 e 20."),
        previsao(1, "A soma da coluna muda com a troca dos códigos? E o número de lojas em cada região?"),
        code('''
codigo = lojas["regiao"].map({"Capital": 1, "Interior": 2})
trocado = codigo * 10
print("soma com 1 e 2:  ", codigo.sum())
print("soma com 10 e 20:", trocado.sum())
print()
print("lojas por região, nos dois casos:")
print(lojas["regiao"].value_counts().to_string())
print()
conferir("soma com 1 e 2", codigo.sum(), 18, unidade="")
conferir("soma com 10 e 20", trocado.sum(), 180, unidade="")'''),
        visto(1, "Por que a soma dos códigos não tem significado?"),
        md("## Teste 2: porcentagem acumulada por faixa de tamanho\n\nA base reúne as empresas com empregados nascidas em 2021 no Brasil (IBGE)."),
        previsao(2, "Que proporção das empresas nascidas em 2021 tinha até 49 pessoas?"),
        code('''
tabela = nascimentos[["faixa", "nascimentos"]].copy()
tabela["porcentagem"] = 100 * tabela["nascimentos"] / tabela["nascimentos"].sum()
tabela["acumulada"] = tabela["porcentagem"].cumsum()
print(tabela.round(1).to_string(index=False))
print()
conferir("até 9 pessoas", tabela["porcentagem"].iloc[0], 93.0, tolerancia=0.05)
conferir("até 49 pessoas", tabela["acumulada"].iloc[1], 99.3, tolerancia=0.06)'''),
        visto(2, "Que pergunta a porcentagem acumulada responde? Por que ela exige categorias com ordem?"),
        md("## Teste 3: diferença em pontos percentuais e em proporção\n\nEscolha o setor na lista e registre a previsão antes de executar."),
        previsao(3, "Qual das duas formas de comparação resulta no maior número?"),
        escolha(3, "setor", SETORES, "Indústrias extrativas", '''
no_ma, no_br = 100 * maranhao[setor] / total_ma, 100 * brasil[setor] / total_br
print(f"Maranhão: {br(no_ma, 2)}%     Brasil: {br(no_br, 2)}%")
print()
print(f"diferença:  {br(no_ma - no_br, 2)} ponto(s) percentual(is)")
print(f"proporção:  o Maranhão tem {br(abs(100 * (no_ma / no_br - 1)), 0)}% a {'mais' if no_ma > no_br else 'menos'} que o Brasil")
print("Fonte: IBGE, Cadastro Central de Empresas (2024).")''', "escolha o setor"),
        visto(3, "Escreva as duas porcentagens, a diferença em pontos e a proporção.")] + fecho(
        "O comércio reúne 41,4% das empresas do Maranhão e 27,4% das empresas do Brasil, uma diferença de 14,0 pontos percentuais (IBGE, 2024).",
        "Qual das duas comparações você apresentaria a um sócio? Justifique.", 3)


def capitulo_3():
    return abertura(3, "escolha entre média e mediana", "quatro", [
        ("Média", "Soma dos valores dividida pelo número de casos"), ("Mediana", "Valor central dos casos em ordem"),
        ("Média ponderada", "Média em que cada valor participa conforme o seu peso")]) + [
        preparar({"cvm": "cvm_receita_2024.csv"}),
        md("## Teste 1: média e mediana sem o salário do diretor\n\nOs nove salários, em mil reais, são 2,0 / 2,0 / 2,2 / 2,5 / 2,5 / 2,6 / 2,8 / 3,4 / 25,0. O último é o do diretor."),
        previsao(1, "Qual será a média sem o salário do diretor? E a mediana?"),
        code('''
salarios = pd.Series([2.0, 2.0, 2.2, 2.5, 2.5, 2.6, 2.8, 3.4, 25.0])
sem_diretor = salarios[salarios < 25]
print(f"com o diretor: média {br(salarios.mean(), 1)}   mediana {br(salarios.median(), 1)}")
print(f"sem o diretor: média {br(sem_diretor.mean(), 1)}   mediana {br(sem_diretor.median(), 1)}")
print()
conferir("média sem o diretor", sem_diretor.mean(), 2.5, unidade=" mil")
conferir("mediana sem o diretor", sem_diretor.median(), 2.5, unidade=" mil")'''),
        visto(1, "Qual das duas medidas mudou e qual permaneceu igual? Por quê?"),
        md("## Teste 2: receita sem as dez maiores companhias\n\nA base traz a receita de 2024 de 449 companhias abertas, em bilhões de reais (CVM)."),
        previsao(2, "Sem as dez maiores companhias, qual das duas medidas cai mais: a média ou a mediana?"),
        code('''
receita = cvm["receita_bi"]
dez = cvm.nlargest(10, "receita_bi")
resto = receita.drop(dez.index)
print(dez[["companhia", "receita_bi"]].round(0).to_string(index=False))
print()
print(f"todas (449):        média {br(receita.mean(), 1)}   mediana {br(receita.median(), 2)}")
print(f"sem as dez maiores: média {br(resto.mean(), 1)}   mediana {br(resto.median(), 2)}")
print(f"as dez somam {br(100 * dez['receita_bi'].sum() / receita.sum(), 0)}% de toda a receita")
print()
conferir("média sem as dez", resto.mean(), 7.1, tolerancia=0.05, unidade=" bi")
conferir("mediana sem as dez", resto.median(), 2.06, unidade=" bi")'''),
        visto(2, "Qual medida caiu mais? O que o resultado mostra sobre a média?"),
        md("## Teste 3: preço médio ponderado do litro\n\nA frota comprou 900 litros a R$ 5,80 e 100 litros a R$ 6,80."),
        previsao(3, "Se a compra mais cara também passar para 900 litros, qual será o preço médio?"),
        code('''
preco = np.array([5.80, 6.80])
for litros in ([900, 100], [900, 900]):
    gasto = (preco * litros).sum()
    print(f"litros {litros}: gasto de R$ {br(gasto, 2)} em {br(sum(litros))} litros = R$ {br(gasto / sum(litros), 2)} por litro")
print()
conferir("900 e 100 litros", np.average(preco, weights=[900, 100]), 5.90, unidade=" reais")
conferir("900 e 900 litros", np.average(preco, weights=[900, 900]), 6.30, unidade=" reais")'''),
        visto(3, "Em que situação a média ponderada é igual à média simples?"),
        md("## Teste 4: medida adequada a um setor\n\nEscolha o setor na lista e registre a previsão antes de executar."),
        previsao(4, "A média e a mediana da receita terão valores próximos ou distantes?"),
        escolha(4, "setor", SETORES_CVM, "Comércio (Atacado e Varejo)", '''
grupo = cvm[cvm["setor"] == setor]
print(f"{setor}: {len(grupo)} companhias (CVM, 2024)")
print(f"média   R$ {br(grupo['receita_bi'].mean(), 1)} bilhões")
print(f"mediana R$ {br(grupo['receita_bi'].median(), 1)} bilhões")
print()
print("as três maiores:")
print(grupo.nlargest(3, "receita_bi")[["companhia", "receita_bi"]].round(1).to_string(index=False))''', "escolha o setor"),
        visto(4, "Quais são os dois valores? Qual deles representa melhor as companhias do setor?")] + fecho(
        "Em 2024, metade das 449 companhias abertas teve receita de até R$ 2,1 bilhões. A média foi de R$ 12,3 bilhões, elevada por poucas empresas muito grandes (CVM, 2025).",
        "Que valor você usaria como referência para classificar uma empresa desse setor como grande?", 4)


def capitulo_5():
    return abertura(5, "histograma, quartis e assimetria", "quatro", [
        ("Histograma", "Gráfico de colunas com o número de casos em cada faixa"),
        ("Quartis", "Três valores que dividem os casos em ordem em quatro partes iguais"),
        ("Assimetria", "Diferença de comprimento entre as duas caudas da distribuição")]) + [
        preparar({"postos": "postos_gasolina_ma_2025.csv", "lojas": "rede_12_lojas.csv", "cvm": "cvm_receita_2024.csv"}, DESENHO),
        md("## Teste 1: histograma com três larguras de faixa\n\nOs três gráficos usam os mesmos 236 postos, com faixas de 5, 10 e 40 centavos."),
        previsao(1, "Quantos picos terá o histograma com faixas de 40 centavos? E com faixas de 10 centavos?"),
        code('''
fig, eixos = plt.subplots(1, 3, figsize=(13, 3.4))
for ax, largura in zip(eixos, (0.05, 0.10, 0.40)):
    ax.hist(postos["preco_medio"], bins=np.arange(5.2, 7.2 + largura, largura), color=AZUL, edgecolor="white")
    ax.set_title(f"faixas de {largura * 100:.0f} centavos"); ax.set_xlabel("preço (R$ por litro)")
eixos[0].set_ylabel("postos")
plt.tight_layout(); plt.show()
conferir("postos na base", len(postos), 236, unidade=" postos")
conferir("preço médio", postos["preco_medio"].mean(), 5.97, unidade=" reais")'''),
        visto(1, "O que mudou entre os três histogramas, se os dados são os mesmos?"),
        md("## Teste 2: desvio padrão dentro de cada grupo\n\nO desvio padrão dos 236 postos é de R$ 0,37. A célula separa a Ilha de São Luís do continente."),
        previsao(2, "Dentro da Ilha, o desvio padrão será maior ou menor que R$ 0,37? E no continente?"),
        code('''
postos["grupo"] = np.where(postos["municipio"].isin(["SAO LUIS", "SAO JOSE DE RIBAMAR"]), "Ilha", "Continente")
grupos = postos.groupby("grupo")["preco_medio"].agg(postos="size", media="mean", desvio=lambda v: v.std(ddof=0))
print(grupos.round(2).to_string())
print()
conferir("média da Ilha", grupos.loc["Ilha", "media"], 5.70, unidade=" reais")
conferir("desvio da Ilha", grupos.loc["Ilha", "desvio"], 0.12, tolerancia=0.006, unidade=" reais")
conferir("média do continente", grupos.loc["Continente", "media"], 6.31, unidade=" reais")
conferir("desvio do continente", grupos.loc["Continente", "desvio"], 0.30, tolerancia=0.006, unidade=" reais")'''),
        visto(2, "Por que os dois desvios são menores que o do conjunto?"),
        md("## Teste 3: posição de uma loja entre os quartis\n\nA tabela traz as 12 lojas em ordem de faturamento (mil reais)."),
        previsao(3, "A loja L08 fatura 95 mil reais. Em que quarto da distribuição ela está?"),
        code('''
q1, mediana, q3 = lojas["faturamento_mil"].quantile([.25, .5, .75])
print(f"1º quartil {br(q1)}   mediana {br(mediana)}   3º quartil {br(q3)}")
ordem = lojas.sort_values("faturamento_mil")[["loja", "faturamento_mil"]]
print(ordem.to_string(index=False))
print()
conferir("1º quartil", q1, 90, unidade=" mil"); conferir("mediana", mediana, 100, unidade=" mil"); conferir("3º quartil", q3, 110, unidade=" mil")'''),
        visto(3, "Entre que valores a L08 está? Quantas lojas faturam menos que ela?"),
        md("## Teste 4: distribuição de um setor à sua escolha\n\nEscolha o setor na lista e registre a previsão antes de executar."),
        previsao(4, "A cauda longa ficará à direita ou à esquerda?"),
        escolha(4, "setor", SETORES_CVM, "Energia Elétrica", '''
v = cvm.loc[cvm["setor"] == setor, "receita_bi"]
q1, mediana, q3 = v.quantile([.25, .5, .75])
fig, (a, b) = plt.subplots(2, 1, figsize=(10, 4.6), sharex=True, gridspec_kw={"height_ratios": [3, 1]})
a.hist(v, bins=20, color=AZUL, edgecolor="white"); a.axvline(v.mean(), color=VERDE, lw=3, label="média"); a.axvline(mediana, color=VIOLETA, lw=3, ls="--", label="mediana")
a.set_ylabel("companhias"); a.set_title(setor); a.legend()
b.boxplot(v, vert=False, widths=.6); b.set_yticks([]); b.set_xlabel("receita de 2024 (R$ bilhões)")
plt.tight_layout(); plt.show()
print(f"{len(v)} companhias   média {br(v.mean(), 1)}   mediana {br(mediana, 1)}   metade central: de {br(q1, 1)} a {br(q3, 1)} (em R$ bilhões, CVM, 2024)")''', "escolha o setor"),
        visto(4, "De que lado está a cauda longa? Que efeito ela tem sobre a média?")] + fecho(
        "Metade das 449 companhias abertas teve receita entre R$ 0,6 e R$ 7,8 bilhões em 2024, com mediana de R$ 2,1 bilhões (CVM, 2025).",
        "A transportadora deve usar um ou dois preços de referência? Justifique.", 4)


def capitulo_7():
    return abertura(7, "probabilidade e escore z", "quatro", [
        ("Probabilidade", "Proporção de vezes em que um resultado ocorre em muitas repetições"),
        ("Curva normal", "Distribuição simétrica, com um único pico na média"),
        ("Escore z", "Distância entre um valor e a média, em número de desvios padrão")]) + [
        preparar({"postos": "postos_gasolina_ma_2025.csv"}, DESENHO),
        md("## Teste 1: proporção de atrasos e número de entregas\n\nCada entrega tem 20% de probabilidade de atrasar. A célula repete a contagem cinco vezes."),
        previsao(1, "Com 10 entregas, a proporção de atrasos ficará próxima de 20%? E com 10.000?"),
        code('''
acaso = np.random.default_rng(7)
for n in (10, 100, 10_000):
    partes = 100 * acaso.binomial(n, .20, size=5) / n
    print(f"{br(n):>6} entregas, cinco vezes: " + "   ".join(f"{br(p, 1)}%" for p in partes))
print()
muitas = 100 * acaso.binomial(10_000, .20, size=2_000) / 10_000
dentro = 100 * ((muitas >= 19) & (muitas <= 21)).mean()
conferir("vezes entre 19% e 21%, com 10.000", dentro, 98.8, tolerancia=1.2)'''),
        visto(1, "O que mudou entre 10 e 10.000 entregas?"),
        md("## Teste 2: pacotes a até dois desvios da média\n\nA máquina enche pacotes com média de 500 g e desvio padrão de 10 g."),
        previsao(2, "Quantos dos mil pacotes ficarão entre 480 g e 520 g?"),
        code('''
pacotes = np.random.default_rng(3).normal(500, 10, size=1_000)
fig, ax = plt.subplots(figsize=(10, 3.4))
ax.hist(pacotes, bins=np.arange(465, 537, 2.5), color=AZUL, edgecolor="white"); ax.axvspan(480, 520, color=VERDE, alpha=.15)
ax.set_xlabel("peso (g)"); ax.set_ylabel("pacotes"); plt.show()
for k in (1, 2, 3):
    print(f"até {k} desvio(s) da média: {((pacotes >= 500 - 10 * k) & (pacotes <= 500 + 10 * k)).sum()} pacotes")
print()
conferir("pacotes entre 480 e 520 g", ((pacotes >= 480) & (pacotes <= 520)).sum(), 954, tolerancia=20, unidade=" pacotes")'''),
        visto(2, "Quantos pacotes ficaram no intervalo? Os demais indicam falha da máquina?"),
        md("## Teste 3: escore z do mesmo preço em duas cidades\n\nUm posto cobra R$ 5,95 por litro."),
        previsao(3, "O preço de R$ 5,95 tem escore z positivo ou negativo em São Luís? E em Imperatriz?"),
        code('''
z = {}
for cidade in ("SAO LUIS", "IMPERATRIZ"):
    p = postos.loc[postos["municipio"] == cidade, "preco_medio"]
    z[cidade] = (5.95 - p.mean()) / p.std(ddof=0)
    print(f"{cidade:11s} média {br(p.mean(), 2)}   desvio {br(p.std(ddof=0), 2)}   z de 5,95 = {br(z[cidade], 1)}")
print()
conferir("z em São Luís", z["SAO LUIS"], 1.9, tolerancia=0.05, unidade="")
conferir("z em Imperatriz", z["IMPERATRIZ"], -1.2, tolerancia=0.05, unidade="")'''),
        visto(3, "O preço está acima ou abaixo da média de cada cidade? Compare os dois escores z."),
        md("## Teste 4: postos mais distantes da média de uma cidade\n\nEscolha a cidade na lista e registre a previsão antes de executar."),
        previsao(4, "Algum posto ficará a mais de dois desvios padrão da média?"),
        escolha(4, "cidade", CIDADES, "SAO LUIS", '''
p = postos[postos["municipio"] == cidade].copy()
p["z"] = (p["preco_medio"] - p["preco_medio"].mean()) / p["preco_medio"].std(ddof=0)
p["longe"] = p["z"].abs()
print(f"{cidade}: {len(p)} postos, média {br(p['preco_medio'].mean(), 2)}, desvio {br(p['preco_medio'].std(ddof=0), 2)} (ANP, 2025)")
print()
print("os três mais distantes da média:")
print(p.nlargest(3, "longe")[["posto", "preco_medio", "z"]].round(2).to_string(index=False))
print()
print("postos a mais de dois desvios:", (p["longe"] > 2).sum())''', "escolha a cidade"),
        visto(4, "Qual posto está mais distante da média? A quantos desvios padrão?")] + fecho(
        "Em São Luís, o posto P232 cobrou em média R$ 6,37 em 2025, 5 desvios acima da média da cidade (ANP, 2025). A conclusão sobre abuso de preço exige verificar o registro do preço e o número de coletas do posto.",
        "Um pacote com z = −3 justifica a parada da máquina? Justifique.", 4)


def capitulo_8():
    return abertura(8, "sorteio de amostras e viés", "quatro", [
        ("População", "Conjunto de todos os casos de interesse da pesquisa"), ("Amostra", "Parte observada da população"),
        ("Estimativa", "Valor calculado na amostra para representar o da população"),
        ("Amostra estratificada", "Sorteio feito dentro de cada grupo, na proporção do grupo na população")]) + [
        preparar({"postos": "postos_gasolina_ma_2025.csv"}, DESENHO + '''
preco = postos["preco_medio"].to_numpy()
VERDADE = preco.mean()


def medias(valores, n, vezes, semente=8):
    """Média de cada uma das `vezes` amostras de n valores, sem repetir caso na mesma amostra."""
    acaso = np.random.default_rng(semente)
    return np.array([acaso.choice(valores, n, replace=False).mean() for _ in range(vezes)])
'''),
        md("## Teste 1: médias de cinco amostras\n\nA média dos 236 postos é de R$ 5,97. Neste exercício, a média da população é conhecida. Em uma pesquisa por amostra, ela é desconhecida."),
        previsao(1, "Cinco amostras de 30 postos terão médias iguais?"),
        code('''
cinco = medias(preco, 30, 5)
for i, m in enumerate(cinco, 1):
    print(f"amostra {i}: R$ {br(m, 2)}   ({'+' if m > VERDADE else ''}{br(100 * (m - VERDADE), 0)} centavos)")
print()
conferir("média da população", VERDADE, 5.97, unidade=" reais")'''),
        visto(1, "Alguma amostra teve média igual à da população? Qual foi o erro amostral de cada uma?"),
        md("## Teste 2: tamanho da amostra e erro típico\n\nSão mil amostras de cada tamanho. A distância típica é o desvio das médias em torno da média da população."),
        previsao(2, "De 10 para 100 postos, a distância típica entre a estimativa e o parâmetro cai para a metade, um quarto ou um décimo?"),
        code('''
fig, ax = plt.subplots(figsize=(10, 3.6)); tipica = {}
for n, cor in ((10, CORAL), (30, AMBAR), (100, AZUL)):
    m = medias(preco, n, 1_000); tipica[n] = 100 * np.sqrt(((m - VERDADE) ** 2).mean())
    ax.hist(m, bins=np.arange(5.5, 6.5, .02), alpha=.6, color=cor, label=f"{n} postos")
    print(f"{n:>3} postos: distância típica de {br(tipica[n], 1)} centavos")
ax.axvline(VERDADE, color=VERDE, lw=3); ax.set_xlabel("média da amostra (R$ por litro)"); ax.legend(); plt.show()
conferir("com 10 postos", tipica[10], 11.6, tolerancia=0.8, unidade=" centavos")
conferir("com 100 postos", tipica[100], 2.8, tolerancia=0.4, unidade=" centavos")'''),
        visto(2, "Em quantas vezes a amostra aumentou? Em quantas vezes a distância típica diminuiu?"),
        md("## Teste 3: amostra restrita à capital\n\nA equipe sorteia somente postos de São Luís, para reduzir o custo das visitas."),
        previsao(3, "O aumento da amostra de 30 para 100 postos da capital aproxima a média de R$ 5,97?"),
        code('''
capital = postos.loc[postos["municipio"] == "SAO LUIS", "preco_medio"].to_numpy()
for n in (30, 60, 100):
    m = medias(capital, n, 500)
    print(f"{n:>3} postos da capital: média típica R$ {br(m.mean(), 2)}, a {br(100 * (VERDADE - m.mean()), 0)} centavos da média da população")
print()
conferir("média da capital", capital.mean(), 5.72, unidade=" reais")'''),
        visto(3, "Que erro a amostra maior reduziu? Que erro permaneceu?"),
        md("## Teste 4: sorteio simples e sorteio estratificado\n\nA semente é o número que define a sequência do sorteio. O mesmo número resulta sempre na mesma amostra."),
        previsao(4, "Em mil sorteios, qual dos dois resulta em médias mais próximas de R$ 5,97: o simples ou o estratificado por cidade?"),
        code('''
#@title Teste 4: digite a semente do sorteio { display-mode: "form" }
semente = 2026 #@param {type:"integer"}

N = 30
cidades = [g["preco_medio"].to_numpy() for _, g in postos.groupby("municipio")]
# vagas de cada cidade na proporção dos postos, com as restantes nas maiores frações
cotas = np.array([N * len(c) / len(postos) for c in cidades]); vagas = np.floor(cotas).astype(int)
vagas[np.argsort(cotas - vagas)[::-1][:N - vagas.sum()]] += 1


def simples(acaso):
    return acaso.choice(preco, N, replace=False).mean()


def estratificada(acaso):
    pesos = np.array([len(c) for c in cidades]); usa = vagas > 0
    m = np.array([acaso.choice(c, v, replace=False).mean() if v else 0 for c, v in zip(cidades, vagas)])
    return (m[usa] * pesos[usa]).sum() / pesos[usa].sum()


acaso = np.random.default_rng(semente)
print(f"a sua amostra simples, semente {semente}:       R$ {br(simples(acaso), 2)}")
print(f"a sua amostra estratificada, semente {semente}: R$ {br(estratificada(acaso), 2)}")
print()
acaso = np.random.default_rng(1)
for nome, f in (("simples", simples), ("estratificada", estratificada)):
    m = np.array([f(acaso) for _ in range(1_000)])
    print(f"{nome:14s} distância típica em mil sorteios: {br(100 * np.sqrt(((m - VERDADE) ** 2).mean()), 1)} centavos")'''),
        visto(4, "Qual técnica teve a menor distância típica? Por que a estratificação por cidade reduz o erro?")] + fecho(
        "Em uma amostra aleatória simples de 30 dos 236 postos pesquisados pela ANP em 11 cidades do Maranhão (semente 2026), o preço médio de 2025 foi de R$ ...",
        "Com orçamento para visitar 30 postos, que técnica de amostragem você usaria?", 4)


def capitulo_9():
    return abertura(9, "margem de erro e tamanho da amostra", "quatro", [
        ("Erro padrão", "Medida de quanto a estimativa varia de um sorteio para outro"),
        ("Margem de erro", "Cerca de 2 erros padrão, com 95% de confiança"),
        ("Intervalo de confiança", "Faixa entre a estimativa menos a margem e a estimativa mais a margem")]) + [
        preparar({"amostra": "amostra_30_postos.csv", "postos": "postos_gasolina_ma_2025.csv"}, DESENHO),
        md("## Teste 1: intervalo de confiança de uma amostra\n\nA base é uma amostra aleatória de 30 postos."),
        previsao(1, "O intervalo de confiança conterá a média da população, de R$ 5,97?"),
        code('''
x = amostra["preco_medio"]
# arredondado a cada etapa, como no cálculo do capítulo
n, media, s = len(x), round(x.mean(), 2), round(x.std(ddof=1), 2)
ep = round(s / np.sqrt(n), 2); margem = 2 * ep
print(f"1. média da amostra     {br(media, 2)}")
print(f"2. desvio da amostra    {br(s, 2)}")
print(f"3. erro padrão          {br(s, 2)} ÷ √{n} = {br(ep, 2)}")
print(f"4. margem               2 × {br(ep, 2)} = {br(margem, 2)}")
print(f"5. intervalo            de {br(media - margem, 2)} a {br(media + margem, 2)}")
print()
conferir("erro padrão", ep, 0.07, unidade=" reais"); conferir("margem", margem, 0.14, tolerancia=0.006, unidade=" reais")
conferir("começo do intervalo", media - margem, 5.79, tolerancia=0.006, unidade=" reais"); conferir("fim do intervalo", media + margem, 6.07, tolerancia=0.006, unidade=" reais")'''),
        visto(1, "Quais são os limites do intervalo? Ele contém R$ 5,97?"),
        md("## Teste 2: intervalos de mil amostras\n\nA célula calcula o intervalo de 95% de confiança de cada amostra."),
        previsao(2, "Entre mil intervalos de 95% de confiança, quantos não conterão R$ 5,97?"),
        code('''
preco = postos["preco_medio"].to_numpy(); verdade = preco.mean(); acaso = np.random.default_rng(9)
sorteios = np.array([acaso.choice(preco, 30, replace=False) for _ in range(1_000)])
m = sorteios.mean(axis=1); e = 2 * sorteios.std(axis=1, ddof=1) / np.sqrt(30)
erram = np.abs(m - verdade) > e
fig, ax = plt.subplots(figsize=(10, 5))
for i in range(60):
    ax.plot([m[i] - e[i], m[i] + e[i]], [i, i], color=CORAL if erram[i] else AMBAR, lw=2)
ax.axvline(verdade, color=VERDE, lw=3); ax.set_yticks([]); ax.set_xlabel("os 60 primeiros intervalos (R$ por litro)"); plt.show()
print(f"{erram.sum()} de 1.000 intervalos não contêm {br(verdade, 2)}")
print()
conferir("intervalos sem a média da população", erram.sum(), 38, tolerancia=17, unidade=" em mil")'''),
        visto(2, "Quantos intervalos não contêm a média da população? É possível identificá-los sem conhecer essa média?"),
        md("## Teste 3: margem de uma amostra quatro vezes maior\n\nA célula calcula a margem de erro de uma porcentagem próxima de 50%."),
        previsao(3, "Se a amostra passar de 100 para 400 pessoas, a margem de 10 pontos cairá para quanto?"),
        code('''
margem_de = lambda n: 100 * 2 * np.sqrt(.25 / n)
for n in (100, 400, 1_600):
    print(f"{br(n):>5} pessoas: margem de {br(margem_de(n), 1)} pontos")
print()
conferir("com 400 pessoas", margem_de(400), 5, unidade=" pontos"); conferir("com 1.600 pessoas", margem_de(1600), 2.5, unidade=" pontos")'''),
        visto(3, "Quantas vezes a amostra precisa aumentar para reduzir a margem pela metade?"),
        md("## Teste 4: planejamento com orçamento definido\n\nCada entrevista custa R$ 15. Mova o controle até que o custo seja compatível com o orçamento."),
        previsao(4, "Que margem é possível obter com R$ 6 mil?"),
        code('''
#@title Teste 4: escolha a margem, em pontos { display-mode: "form" }
margem_escolhida = 5 #@param {type:"slider", min:2, max:10, step:1}

pessoas = int(np.ceil((1.96 * 100 / margem_escolhida) ** 2 * .25 - 1e-9))
print(f"margem de {margem_escolhida} pontos, com 95% de confiança: {br(pessoas)} pessoas, R$ {br(15 * pessoas)}")
print("O cálculo supõe o sorteio das pessoas em um cadastro. Sem sorteio, a margem não se aplica.")
print()
conferir("margem com 400 entrevistas (R$ 6 mil)", 100 * 1.96 * np.sqrt(.25 / 400), 4.9, unidade=" pontos")'''),
        visto(4, "Que margem é compatível com o orçamento? Informe o número de pessoas e o custo.")] + fecho(
        "Serão sorteadas 385 pessoas do cadastro de clientes da loja, para uma margem de 5 pontos, com 95% de confiança, ao custo de R$ 5.775.",
        "Em que situação se justifica pagar quatro vezes mais para reduzir a margem pela metade?", 4)


def capitulo_11():
    return abertura(11, "teste t e valor-p", "quatro", [
        ("Valor-p", "Probabilidade de um resultado tão extremo quanto o observado, se H0 for verdadeira"),
        ("Nível de significância", "Limite do valor-p definido antes do teste, de 5% nesta atividade"),
        ("t", "Diferença entre as médias dividida pelo erro padrão da diferença")]) + [
        preparar({"postos": "postos_gasolina_ma_2025.csv"}, '''from scipy import stats


def testar(a, b):
    """Diferença, t e valor-p, sem supor que os dois grupos variam igual (teste de Welch)."""
    r = stats.ttest_ind(a, b, equal_var=False)
    return np.mean(a) - np.mean(b), r.statistic, r.pvalue
'''),
        md("## Teste 1: efeito de um valor extremo sobre t\n\nOs dados são as vendas do dia nas 6 lojas com a vitrine nova e nas 6 lojas com a antiga."),
        previsao(1, "Se a loja que vendeu 15 tivesse vendido 45, o valor de t aumentaria ou diminuiria?"),
        code('''
antiga = [5, 7, 3, 9, 6, 6]
resultado = {}
for nome, nova in (("como foi", [8, 12, 9, 15, 11, 11]), ("com 45 no lugar de 15", [8, 12, 9, 45, 11, 11])):
    ep = np.sqrt(np.var(nova, ddof=1) / 6 + np.var(antiga, ddof=1) / 6)
    d, t, p = testar(nova, antiga); resultado[nome] = t
    print(f"{nome:22s} diferença {br(d, 1):>4} ÷ erro padrão {br(ep, 2)} = t {br(t, 2)}   p = {br(p, 3)}")
print()
conferir("t, como foi", resultado["como foi"], 3.87, unidade="")
conferir("t, com 45", resultado["com 45 no lugar de 15"], 1.70, unidade="")'''),
        visto(1, "A diferença aumentou e t diminuiu. Por quê?"),
        md("## Teste 2: diferença entre as bandeiras em cada cidade\n\nO teste compara os postos de rede com os de bandeira branca dentro da mesma cidade."),
        previsao(2, "O teste rejeita H0 em São Luís, em Imperatriz e em São José de Ribamar?"),
        code('''
valor_p = {}
for cidade in ("SAO LUIS", "IMPERATRIZ", "SAO JOSE DE RIBAMAR"):
    c = postos[postos["municipio"] == cidade]
    rede, branca = c.loc[c["bandeira"] == "de rede", "preco_medio"], c.loc[c["bandeira"] == "branca", "preco_medio"]
    d, t, p = testar(rede, branca); valor_p[cidade] = p
    print(f"{cidade:20s} rede {br(rede.mean(), 2)} ({len(rede)})  branca {br(branca.mean(), 2)} ({len(branca)})  "
          f"diferença {br(100 * d, 0)} centavos  t = {br(t, 2)}  p = {br(p, 2)}")
print()
conferir("p em São Luís", valor_p["SAO LUIS"], 0.021, tolerancia=0.001, unidade="")
conferir("p em Imperatriz", valor_p["IMPERATRIZ"], 0.45, unidade="")
conferir("p em São José de Ribamar", valor_p["SAO JOSE DE RIBAMAR"], 0.55, unidade="")'''),
        visto(2, "Em Imperatriz a diferença é maior e o teste não rejeita. Por quê?"),
        md("## Teste 3: tamanho da amostra e valor-p\n\nA diferença é sempre de 50 centavos, com desvio padrão de R$ 10."),
        previsao(3, "Com quantos visitantes por grupo o valor-p fica abaixo de 5%?"),
        code('''
def p_com(n, diferenca=0.5, desvio=10):
    t = diferenca / (desvio * np.sqrt(2 / n))
    return 2 * stats.t.sf(t, 2 * n - 2)

for n in (100, 1_000, 3_000, 3_100, 10_000):
    print(f"{br(n):>6} por grupo: p = {br(p_com(n), 4)}  {'rejeita' if p_com(n) < .05 else 'não rejeita'}")
corte = next(n for n in range(2_900, 3_300) if p_com(n) < .05)
print()
conferir("a partir de quantos por grupo", corte, 3100, tolerancia=40, unidade=" visitantes")'''),
        visto(3, "O que aumentou entre as linhas e o que permaneceu igual?"),
        md("## Teste 4: vinte testes sem diferença real\n\nOs dois grupos de cada comparação são sorteados da mesma população. H0 é verdadeira nas vinte comparações."),
        previsao(4, "Em quantas das 20 comparações o teste rejeitará H0?"),
        code('''
acaso = np.random.default_rng(20)
p20 = np.array([testar(acaso.normal(100, 15, 30), acaso.normal(100, 15, 30))[2] for _ in range(20)])
print("os 20 valores-p, do menor ao maior:", "  ".join(br(p, 2) for p in np.sort(p20)))
print("rejeições incorretas de H0 nesta rodada:", (p20 < .05).sum())
rodadas = stats.ttest_ind(acaso.normal(100, 15, (1_000, 20, 30)), acaso.normal(100, 15, (1_000, 20, 30)), axis=2).pvalue < .05
print(f"em mil rodadas: {br(rodadas.sum(axis=1).mean(), 1)} por rodada, em média, e pelo menos uma em {br(100 * rodadas.any(axis=1).mean(), 0)}% delas")
print()
conferir("rejeições incorretas por rodada", rodadas.sum(axis=1).mean(), 1, tolerancia=0.12, unidade="")
conferir("rodadas com pelo menos uma", 100 * rodadas.any(axis=1).mean(), 64, tolerancia=5)'''),
        visto(4, "Que problema existe em um relatório que apresenta somente o teste que rejeitou H0?")] + fecho(
        "Em São Luís, os 56 postos de rede cobraram em média R$ 5,74 e os 45 de bandeira branca, R$ 5,69, uma diferença de 5 centavos (t = 2,35 e p = 0,02) (ANP, 2025).",
        "O gestor de uma frota deve escolher o posto pela bandeira? E pela cidade?", 4)


def capitulo_12():
    return abertura(12, "qui-quadrado e poder do teste", "quatro", [
        ("Contagem esperada", "Contagem que ocorreria se as variáveis não tivessem relação"),
        ("Qui-quadrado (χ²)", "Medida da distância entre a tabela observada e a esperada"),
        ("Erro tipo I", "Rejeitar H0 quando ela é verdadeira"), ("Erro tipo II", "Não rejeitar H0 quando ela é falsa")]) + [
        preparar({"cvm": "cvm_receita_2024.csv"}, '''from scipy import stats


def qui(tabela):
    """Qui-quadrado, valor-p e contagens esperadas."""
    r = stats.chi2_contingency(np.asarray(tabela), correction=False)
    return r.statistic, r.pvalue, r.expected_freq
'''),
        md("## Teste 1: qui-quadrado com uma diferença menor\n\nA pesquisa sorteou 100 clientes para receber o cupom e 100 para não receber. Voltaram 60 e 40."),
        previsao(1, "Se 55 clientes voltassem com o cupom e 45 sem ele, o qui-quadrado cairia de 8 para quanto?"),
        code('''
x2 = {}
for com, sem in ((60, 40), (55, 45)):
    tabela = np.array([[com, 100 - com], [sem, 100 - sem]]); x2[com], p, esperada = qui(tabela)
    partes = (tabela - esperada) ** 2 / esperada
    print(f"voltaram {com} e {sem}, com contagem esperada de {br(esperada[0, 0])} em cada grupo")
    print("   cada célula contribui com", "  ".join(br(v, 1) for v in partes.ravel()), f"  soma = {br(x2[com], 1)}   p = {br(p, 3)}")
print()
conferir("qui-quadrado com 60 e 40", x2[60], 8, unidade=""); conferir("qui-quadrado com 55 e 45", x2[55], 2, unidade="")'''),
        visto(1, "A diferença caiu para a metade e o qui-quadrado, para um quarto. Por quê?"),
        md("## Teste 2: lucro por faixa de receita\n\nAs 449 companhias abertas estão divididas em quatro faixas de receita, com cerca de 112 em cada uma."),
        previsao(2, "A proporção de companhias com lucro aumenta a cada faixa?"),
        code('''
faixa = pd.qcut(cvm["receita_bi"], 4, labels=["1ª, a menor", "2ª", "3ª", "4ª, a maior"])
tabela = pd.crosstab(faixa, cvm["lucro_bi"] > 0).rename(columns={False: "sem lucro", True: "com lucro"})
tabela["com lucro (%)"] = 100 * tabela["com lucro"] / tabela.sum(axis=1)
print(tabela.round(0).astype(int).to_string())
x, p, esperada = qui(tabela[["sem lucro", "com lucro"]])
print(f"qui-quadrado = {br(x, 1)}   p {'< 0,001' if p < .001 else '= ' + br(p, 3)}   menor contagem esperada: {br(esperada.min(), 0)}")
print()
conferir("lucro na 1ª faixa", tabela["com lucro (%)"].iloc[0], 48, tolerancia=0.5)
conferir("lucro na 4ª faixa", tabela["com lucro (%)"].iloc[3], 81, tolerancia=0.5)
conferir("qui-quadrado", x, 39.6, tolerancia=0.05, unidade="")'''),
        visto(2, "Entre quais faixas está o maior aumento?"),
        md("## Teste 3: efeitos não detectados\n\nNesta simulação, o cupom tem efeito de 10 pontos percentuais, com retorno de 50% contra 40%. A célula repete a pesquisa mil vezes."),
        previsao(3, "Entre mil pesquisas com 100 clientes por grupo, quantas não detectam o efeito?"),
        code('''
def rejeitam(n, com, sem=.40, vezes=1_000, semente=12):
    acaso = np.random.default_rng(semente)
    a, b = acaso.binomial(n, com, vezes), acaso.binomial(n, sem, vezes); m = (a + b) / (2 * n)
    return int((n * ((a / n - m) ** 2 + (b / n - m) ** 2) / (m * (1 - m)) > 3.841).sum())

print("sem efeito do cupom, erros tipo I em mil:", rejeitam(100, .40))
perdidos = {n: 1_000 - rejeitam(n, .50) for n in (50, 100, 400)}
for n, k in perdidos.items():
    print(f"com {n:>3} clientes por grupo, erros tipo II em mil: {k}")
print()
conferir("erros tipo II com 100", perdidos[100], 690, tolerancia=45, unidade=""); conferir("erros tipo II com 400", perdidos[400], 186, tolerancia=40, unidade="")'''),
        visto(3, "Que risco uma amostra pequena traz para a avaliação do cupom?"),
        md("## Teste 4: escolha do teste\n\nA escolha depende do tipo da variável medida, que pode ser categórica ou quantitativa."),
        previsao(4, "Qual das perguntas exige o qui-quadrado? \"O tempo de entrega difere entre duas transportadoras?\" ou \"A forma de pagamento difere entre duas lojas?\""),
        code('''
#@title Teste 4: escolha o teste de cada pergunta { display-mode: "form" }
tempo_entre_transportadoras = "teste t" #@param ["teste t", "qui-quadrado"]
pagamento_entre_lojas = "qui-quadrado" #@param ["teste t", "qui-quadrado"]
salario_por_genero = "teste t" #@param ["teste t", "qui-quadrado"]
defeito_por_turno = "qui-quadrado" #@param ["teste t", "qui-quadrado"]

certas = {"tempo_entre_transportadoras": "teste t", "pagamento_entre_lojas": "qui-quadrado", "salario_por_genero": "teste t", "defeito_por_turno": "qui-quadrado"}
for nome, certa in certas.items():
    print("[ok]" if globals()[nome] == certa else "[X ]", nome.replace("_", " "))
print("Tempo e salário são variáveis quantitativas. Pagamento e defeito (sim ou não) são categóricas.")'''),
        visto(4, "Que critério define a escolha entre os dois testes?")] + fecho(
        "Das 224 maiores companhias abertas, 80% tiveram lucro em 2024, contra 62% das 225 menores, uma diferença de 18 pontos percentuais (χ² = 17,9 e p < 0,001) (CVM, 2025).",
        "A loja abandonou o cupom depois de uma pesquisa com 50 clientes por grupo. Que orientação você daria ao gerente?", 4)


def capitulo_13():
    return abertura(13, "correlação e reta de regressão", "quatro", [
        ("Correlação (r)", "Medida da relação linear entre duas variáveis, de −1 a +1"),
        ("Inclinação", "Variação de y quando x aumenta uma unidade"),
        ("R²", "Proporção da variação de y que acompanha a reta")]) + [
        preparar({"lojas": "rede_12_lojas.csv", "cvm": "cvm_receita_2024.csv", "precos": "gasolina_etanol_148_postos.csv"}, DESENHO + '''from scipy import stats
'''),
        md("## Teste 1: previsão com a reta\n\nA reta das 12 lojas é faturamento = 25 + 12,5 × anúncios, em mil reais."),
        previsao(1, "Qual é o faturamento estimado de uma loja que gasta R$ 6 mil em anúncios?"),
        code('''
r = stats.linregress(lojas["anuncios_mil"], lojas["faturamento_mil"])
print(f"faturamento = {br(r.intercept, 1)} + {br(r.slope, 1)} × anúncios    r = {br(r.rvalue, 2)}    R² = {br(r.rvalue ** 2, 2)}")
fig, ax = plt.subplots(figsize=(9, 3.8)); x = np.array([2, 10])
ax.scatter(lojas["anuncios_mil"], lojas["faturamento_mil"], color=AZUL, s=70); ax.plot(x, r.intercept + r.slope * x, color=VERDE, lw=3)
ax.scatter([6], [r.intercept + r.slope * 6], color=AMBAR, s=160, zorder=3); ax.set_xlabel("anúncios (mil R$)"); ax.set_ylabel("faturamento (mil R$)"); plt.show()
print(f"média dos anúncios: {br(lojas['anuncios_mil'].mean(), 1)}   média do faturamento: {br(lojas['faturamento_mil'].mean(), 1)}")
print()
conferir("previsão com 6 mil", r.intercept + r.slope * 6, 100, unidade=" mil"); conferir("R²", r.rvalue ** 2, 0.83, unidade="")'''),
        visto(1, "Qual foi a previsão? Compare o ponto com as médias das duas variáveis."),
        md("## Teste 2: correlação sem a Petrobras\n\nA base traz a receita e o lucro de 449 companhias abertas."),
        previsao(2, "Sem a Petrobras, r aumenta ou diminui?"),
        code('''
maior = cvm["receita_bi"].idxmax(); sem = cvm.drop(maior)
com_r, sem_r = cvm["receita_bi"].corr(cvm["lucro_bi"]), sem["receita_bi"].corr(sem["lucro_bi"])
print("a maior companhia:", cvm.loc[maior, "companhia"])
print(f"com ela:  r = {br(com_r, 2)}")
print(f"sem ela:  r = {br(sem_r, 2)}")
print()
conferir("r com todas", com_r, 0.69, unidade=""); conferir("r sem a maior", sem_r, 0.57, unidade="")'''),
        visto(2, "Qual foi o efeito de uma única companhia, entre 449, sobre a correlação?"),
        md("## Teste 3: preço do etanol a partir do preço da gasolina\n\nA base reúne 148 postos que vendem os dois combustíveis."),
        previsao(3, "Em um posto com gasolina a R$ 6,00, qual é o preço estimado do etanol?"),
        code('''
r = stats.linregress(precos["gasolina"], precos["etanol"])
previsto = r.intercept + r.slope * precos["gasolina"]; erro = 100 * (precos["etanol"] - previsto).abs().mean()
print(f"etanol = {br(r.intercept, 2)} + {br(r.slope, 2)} × gasolina    r = {br(r.rvalue, 2)}    R² = {br(r.rvalue ** 2, 2)}")
print(f"com gasolina a 6,00: etanol a {br(r.intercept + r.slope * 6, 2)}")
print(f"erro médio da reta: {br(erro, 0)} centavos por posto")
print("postos em que o etanol custa até 70% da gasolina:", (precos["etanol"] <= .7 * precos["gasolina"]).sum())
print()
conferir("etanol previsto", r.intercept + r.slope * 6, 4.85, unidade=" reais"); conferir("erro médio", erro, 12, tolerancia=0.5, unidade=" centavos")'''),
        visto(3, "Qual foi a previsão? Qual é o erro médio da reta?"),
        md("## Teste 4: previsão fora da faixa observada\n\nAs lojas gastam de 2 a 10 mil reais em anúncios."),
        previsao(4, "Que faturamento a reta estima para uma loja que gasta R$ 40 mil em anúncios?"),
        code('''
for anuncio in (6, 10, 20, 40):
    aviso = "" if 2 <= anuncio <= 10 else "   <- fora da faixa observada"
    print(f"anúncios de {anuncio:>2} mil: faturamento previsto de {br(25 + 12.5 * anuncio)} mil{aviso}")
print(f"maior faturamento observado: {br(lojas['faturamento_mil'].max())} mil")
print()
conferir("previsão com 40 mil", 25 + 12.5 * 40, 525, unidade=" mil")'''),
        visto(4, "Por que os dados não sustentam essa previsão?")] + fecho(
        "Nos 148 postos que vendem os dois combustíveis, cada real a mais na gasolina acompanha R$ 0,67 a mais no etanol (R² = 0,72), na faixa de R$ 5,50 a R$ 7,01 (ANP, 2025).",
        "O diretor pretende dobrar os anúncios da maior loja, de 10 para 20 mil. Que resposta você daria?", 4)


if __name__ == "__main__":
    todos = [1, 2, 3, 5, 7, 8, 9, 11, 12, 13]
    for n in [int(a) for a in sys.argv[1:]] or todos:
        gerar(n, globals()[f"capitulo_{n}"]())
        print("capitulo", n)

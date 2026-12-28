# -*- coding: utf-8 -*-
"""Gera o notebook do capitulo 4 do livro (dispersao): quatro testes de Previ e Vi.

Os numeros esperados sao os mesmos de capitulos/atividade-04.qmd, conferidos contra os dados
por ferramentas/conferir_numeros.py. O desvio padrao usa ddof=0 (o grupo inteiro), como no capitulo.
"""
import nb_helper as nb


def md(texto):
    return {"tipo": "md", "texto": texto}


def code(texto):
    return {"tipo": "code", "texto": texto}


def previsao(n, pergunta):
    return code(f'''#@title Teste {n}: previsão { '{' } display-mode: "form" { '}' }
#@markdown {pergunta} **Registre a resposta antes de executar o teste.**
previ_{n} = "" #@param {{type:"string"}}
print("Previsão {n}:", previ_{n} or "ainda em branco")''')


def visto(n, pedido):
    return code(f'''#@title Teste {n}: resultado observado { '{' } display-mode: "form" { '}' }
#@markdown {pedido}
vi_{n} = "" #@param {{type:"string"}}
print("Resultado {n}:", vi_{n} or "ainda em branco")''')


CELULAS = [
    md("""# Atividade 4: desvio padrão e coeficiente de variação

A atividade não exige programação. Em cada um dos quatro testes, siga estas etapas:

1. Registre a previsão no campo e execute a célula.
2. Execute o teste e leia o resultado.
3. Escreva o resultado observado, com o número.

Execute as células na ordem em que aparecem (`Shift+Enter`). O notebook já contém os resultados salvos. Por isso, registre a previsão antes de consultar a saída de cada teste.

| Termo | Definição |
|---|---|
| Média | Soma dos valores dividida pelo número de casos |
| Desvio padrão | Medida de quanto os casos costumam se afastar da média, na unidade dos dados |
| Coeficiente de variação (CV) | Desvio padrão dividido pela média, em porcentagem |"""),
    md("""## Preparação

Execute as duas células, sem alterar o conteúdo."""),
    {"tipo": "util"},
    code('''import os
import pandas as pd

# os arquivos vêm do repositório do livro ou da pasta dados/, quando ela existe
ORIGEM = "dados/" if os.path.exists("dados/rede_12_lojas.csv") else (
    "https://raw.githubusercontent.com/tadeugomes/metodos-pesquisa-quantitativa/main/dados/")

lojas = pd.read_csv(ORIGEM + "rede_12_lojas.csv")
postos = pd.read_csv(ORIGEM + "postos_gasolina_ma_2025.csv")
anp = pd.read_csv(ORIGEM + "anp_precos_revenda_ma_2025.csv")


def resumo(dados, grupo, valor):
    """Casos, média, desvio padrão do grupo inteiro (ddof=0) e CV de cada grupo."""
    t = dados.groupby(grupo)[valor].agg(casos="size", media="mean", desvio=lambda v: v.std(ddof=0))
    t["cv_%"] = 100 * t["desvio"] / t["media"]
    return t


def conferir_registro():
    """Diz quais campos ainda estão em branco."""
    nomes = ["previ_1", "vi_1", "previ_2", "vi_2", "previ_3", "vi_3", "previ_4", "vi_4", "frase", "decisao"]
    faltam = [n for n in nomes if not str(globals().get(n, "")).strip()]
    print("Registro completo." if not faltam else "Falta preencher: " + ", ".join(faltam))


print(len(lojas), "lojas |", len(postos), "postos com gasolina")'''),

    md("""## Teste 1: efeito de duas notas extremas

As notas da turma B são 4 / 4,5 / 5 / 5 / 5 / 5 / 5,5 / 6. No teste, a nota 4 passa a ser 0, e a nota 6
passa a ser 10."""),
    previsao(1, "A média muda? E o desvio padrão, que era 0,56?"),
    code('''antes  = pd.Series([4, 4.5, 5, 5, 5, 5, 5.5, 6])
depois = pd.Series([0, 4.5, 5, 5, 5, 5, 5.5, 10])

print("           média   desvio padrão")
print(f"antes      {antes.mean():.2f}    {antes.std(ddof=0):.2f}")
print(f"depois     {depois.mean():.2f}    {depois.std(ddof=0):.2f}")
print()
conferir("média depois da troca", depois.mean(), 5.00, unidade=" pontos")
conferir("desvio padrão depois da troca", depois.std(ddof=0), 2.51, unidade=" pontos")'''),
    visto(1, "Qual medida mudou, qual permaneceu igual e por quê?"),

    md("""## Teste 2: lojas dentro da faixa da meta única

A rede pretende definir uma meta de R$ 100 mil para todas as lojas, com tolerância de R$ 10 mil para mais ou
para menos."""),
    previsao(2, "Quantas das 6 lojas da capital ficam dentro da faixa? E das 6 do interior?"),
    code('''META, FOLGA = 100, 10   # em mil reais

lojas["dentro_da_faixa"] = (lojas["faturamento_mil"] - META).abs() <= FOLGA
print(lojas[["loja", "regiao", "faturamento_mil", "dentro_da_faixa"]]
      .replace({True: "sim", False: "não"}).to_string(index=False))
print()

por_regiao = resumo(lojas, "regiao", "faturamento_mil")
print(por_regiao.round(1).to_string())
print()

dentro = lojas.groupby("regiao")["dentro_da_faixa"].sum()
conferir("lojas da capital dentro da faixa", dentro["Capital"], 2, unidade=" lojas")
conferir("lojas do interior dentro da faixa", dentro["Interior"], 6, unidade=" lojas")
conferir("desvio padrão na capital", por_regiao.loc["Capital", "desvio"], 39.16, unidade=" mil reais")
conferir("desvio padrão no interior", por_regiao.loc["Interior", "desvio"], 6.45, unidade=" mil reais")'''),
    visto(2, "A meta única é adequada às duas regiões? Use o desvio padrão na resposta."),

    md("""## Teste 3: variação dos preços da gasolina e do etanol

Cada caso é um posto do Maranhão, com o seu preço médio de 2025 (ANP). O preço médio do etanol é menor que o da
gasolina, o que torna necessária uma medida de dispersão relativa."""),
    previsao(3, "Em qual dos dois o preço varia mais entre os postos, em proporção da média?"),
    code('''por_posto = (anp[anp["produto"].isin(["GASOLINA", "ETANOL"])]
             .groupby(["produto", "cnpj_da_revenda"], as_index=False)["valor_venda"].mean())

produtos = resumo(por_posto, "produto", "valor_venda")
print(produtos.round(2).to_string())
print()
conferir("desvio padrão da gasolina", produtos.loc["GASOLINA", "desvio"], 0.37, unidade=" reais")
conferir("desvio padrão do etanol", produtos.loc["ETANOL", "desvio"], 0.31, unidade=" reais")
conferir("CV da gasolina", produtos.loc["GASOLINA", "cv_%"], 6.3, tolerancia=0.05)
conferir("CV do etanol", produtos.loc["ETANOL", "cv_%"], 6.3, tolerancia=0.05)'''),
    visto(3, "Por que o desvio padrão e o CV levam a respostas diferentes neste caso?"),

    md("""## Teste 4: comparação de duas cidades

Escolha duas cidades na lista da célula do teste e registre a previsão antes de executá-la."""),
    previsao(4, "Em qual das duas cidades os preços dos postos são mais parecidos?"),
    code('''#@title Teste 4: escolha as duas cidades { display-mode: "form" }
cidade_1 = "SAO LUIS" #@param ["ACAILANDIA", "AMARANTE DO MARANHAO", "BACABAL", "BALSAS", "BARRA DO CORDA", "CODO", "IMPERATRIZ", "PINHEIRO", "PRESIDENTE DUTRA", "SAO JOSE DE RIBAMAR", "SAO LUIS"]
cidade_2 = "BACABAL" #@param ["ACAILANDIA", "AMARANTE DO MARANHAO", "BACABAL", "BALSAS", "BARRA DO CORDA", "CODO", "IMPERATRIZ", "PINHEIRO", "PRESIDENTE DUTRA", "SAO JOSE DE RIBAMAR", "SAO LUIS"]

escolhidas = resumo(postos[postos["municipio"].isin([cidade_1, cidade_2])], "municipio", "preco_medio")
print("Preço médio da gasolina por posto em 2025, em reais por litro (ANP)")
print()
print(escolhidas.round(2).to_string())
if (escolhidas["casos"] == 1).any():
    print()
    print("Atenção: uma das cidades tem um único posto. O desvio padrão igual a zero decorre do número de casos.")'''),
    visto(4, "Qual cidade tem os preços mais parecidos? Escreva os dois desvios padrão."),

    md("""## Frase do relatório e decisão de gestão

A frase informa a média, o desvio padrão, a unidade, o número de postos e a fonte. Modelo:

> "Em 2025, o preço médio da gasolina nos 27 postos pesquisados em Imperatriz foi de R$ 6,35, com desvio
> padrão de R$ 0,33 (ANP, 2025)."

Escreva a frase com uma das cidades escolhidas no teste 4."""),
    code('''#@title Frase do relatório e decisão de gestão { display-mode: "form" }
frase = "" #@param {type:"string"}
#@markdown Em qual das duas cidades é mais útil pesquisar o preço antes de abastecer? Justifique.
decisao = "" #@param {type:"string"}
print("Frase:", frase or "ainda em branco")
print("Decisão:", decisao or "ainda em branco")'''),
    md("""## Atividade complementar: consulta de dados por uma API

**API** é um endereço consultado pelo programa, que responde com os dados e dispensa o download manual do arquivo.
A célula consulta no Banco Central o IPCA de cada mês de 2025. Se o serviço estiver indisponível, ela lê a cópia
guardada no repositório do livro e avisa.

Compare a dispersão do IPCA mensal com a dispersão dos preços da gasolina. Em qual dos dois os valores são mais parecidos?"""),
    code('''# série 433: IPCA mensal, em %
ENDERECO = ("https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados"
            "?formato=json&dataInicial=01/01/2025&dataFinal=31/12/2025")
try:
    ipca = pd.read_json(ENDERECO)["valor"].astype(float)
    origem = "API do Banco Central"
except Exception:
    copia = pd.read_csv(ORIGEM + "bcb_ipca_mensal.csv")
    ipca = copia[copia["data"].str.startswith("2025")]["valor"].astype(float)
    origem = "cópia guardada no repositório (a API não respondeu)"

print("Origem:", origem)
print(f"{len(ipca)} meses | menor {ipca.min():.2f}% | maior {ipca.max():.2f}%")
print(f"média {ipca.mean():.2f}% ao mês | desvio padrão {ipca.std(ddof=0):.2f}")
conferir("média do IPCA mensal de 2025", ipca.mean(), 0.35, unidade="%")'''),

    md("""## Conferência final

Com todos os campos preenchidos, a célula responde `Registro completo.`"""),
    code("conferir_registro()"),
    md("""**Registro do uso de IA.** Se você usou um assistente de IA, registre o pedido enviado e o procedimento de verificação da resposta.

*(escreva aqui)*"""),
]

if __name__ == "__main__":
    nb.gera_notebooks(4, CELULAS, destino="notebooks/capitulo-04/capitulo04.ipynb")

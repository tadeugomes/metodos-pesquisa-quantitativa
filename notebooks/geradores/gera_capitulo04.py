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
    return code(f'''#@title Teste {n}: a sua previsão { '{' } display-mode: "form" { '}' }
#@markdown {pergunta} **Escreva antes de executar o teste.**
previ_{n} = "" #@param {{type:"string"}}
print("Previsão {n}:", previ_{n} or "ainda em branco")''')


def visto(n, pedido):
    return code(f'''#@title Teste {n}: o que você viu { '{' } display-mode: "form" { '}' }
#@markdown {pedido}
vi_{n} = "" #@param {{type:"string"}}
print("Resultado {n}:", vi_{n} or "ainda em branco")''')


CELULAS = [
    md("""# Capítulo 4. Dispersão: o que a média esconde

**Atividade prática.** Você não vai escrever código. Em cada um dos quatro testes:

1. escreva a sua **previsão** no campo e execute a célula;
2. **execute** o teste e leia o resultado;
3. escreva **o que viu**, com o número.

Execute de cima para baixo (`Shift+Enter`). Os resultados já vêm salvos: faça a previsão antes de olhar.

| Palavra | O que quer dizer |
|---|---|
| Média | O centro: a soma dividida pelo número de casos |
| Desvio padrão | Quanto os casos costumam se afastar da média, na unidade dos dados |
| CV | O desvio padrão dividido pela média, em porcentagem |"""),
    md("""## Preparação

Execute as duas células. Não é preciso mudar nada nelas."""),
    {"tipo": "util"},
    code('''import os
import pandas as pd

# os arquivos vêm do repositório do livro; se já estiverem na pasta, são lidos dali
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

    md("""## Teste 1. Duas notas extremas

A turma B tinha notas 4, 4,5, 5, 5, 5, 5, 5,5 e 6. Agora quem tirou 4 passa a ter **0**, e quem tirou 6
passa a ter **10**."""),
    previsao(1, "A média muda? E o desvio padrão, que era 0,56?"),
    code('''antes  = pd.Series([4, 4.5, 5, 5, 5, 5, 5.5, 6])
depois = pd.Series([0, 4.5, 5, 5, 5, 5, 5.5, 10])

print("           média   desvio padrão")
print(f"antes      {antes.mean():.2f}    {antes.std(ddof=0):.2f}")
print(f"depois     {depois.mean():.2f}    {depois.std(ddof=0):.2f}")
print()
conferir("média depois da troca", depois.mean(), 5.00, unidade=" pontos")
conferir("desvio padrão depois da troca", depois.std(ddof=0), 2.51, unidade=" pontos")'''),
    visto(1, "O que mudou, o que ficou igual e por quê?"),

    md("""## Teste 2. A meta única

A rede quer uma meta de **R$ 100 mil** para todas as lojas e aceita R$ 10 mil de diferença, para mais ou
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
    visto(2, "A meta única serve às duas regiões? Use o desvio padrão na resposta."),

    md("""## Teste 3. Gasolina ou etanol?

Cada caso é um posto do Maranhão, com o seu preço médio de 2025 (ANP). O etanol é mais barato que a
gasolina, então as médias são diferentes."""),
    previsao(3, "Em qual dos dois o preço varia mais de um posto para outro, em proporção da média?"),
    code('''por_posto = (anp[anp["produto"].isin(["GASOLINA", "ETANOL"])]
             .groupby(["produto", "cnpj_da_revenda"], as_index=False)["valor_venda"].mean())

produtos = resumo(por_posto, "produto", "valor_venda")
print(produtos.round(2).to_string())
print()
conferir("desvio padrão da gasolina", produtos.loc["GASOLINA", "desvio"], 0.37, unidade=" reais")
conferir("desvio padrão do etanol", produtos.loc["ETANOL", "desvio"], 0.31, unidade=" reais")
conferir("CV da gasolina", produtos.loc["GASOLINA", "cv_%"], 6.3, tolerancia=0.05)
conferir("CV do etanol", produtos.loc["ETANOL", "cv_%"], 6.3, tolerancia=0.05)'''),
    visto(3, "Por que o desvio padrão e o CV contam histórias diferentes aqui?"),

    md("""## Teste 4. Duas cidades, uma frase

Escolha duas cidades na lista da célula do teste. Antes de executá-la, registre a previsão."""),
    previsao(4, "Em qual das duas cidades os postos cobram preços mais parecidos?"),
    code('''#@title Teste 4: escolha as duas cidades { display-mode: "form" }
cidade_1 = "SAO LUIS" #@param ["ACAILANDIA", "AMARANTE DO MARANHAO", "BACABAL", "BALSAS", "BARRA DO CORDA", "CODO", "IMPERATRIZ", "PINHEIRO", "PRESIDENTE DUTRA", "SAO JOSE DE RIBAMAR", "SAO LUIS"]
cidade_2 = "BACABAL" #@param ["ACAILANDIA", "AMARANTE DO MARANHAO", "BACABAL", "BALSAS", "BARRA DO CORDA", "CODO", "IMPERATRIZ", "PINHEIRO", "PRESIDENTE DUTRA", "SAO JOSE DE RIBAMAR", "SAO LUIS"]

escolhidas = resumo(postos[postos["municipio"].isin([cidade_1, cidade_2])], "municipio", "preco_medio")
print("Preço médio da gasolina por posto em 2025, em reais por litro (ANP)")
print()
print(escolhidas.round(2).to_string())
if (escolhidas["casos"] == 1).any():
    print()
    print("Atenção: há cidade com um posto só. Desvio padrão zero, nesse caso, não quer dizer preços iguais.")'''),
    visto(4, "Qual cidade tem preços mais parecidos? Escreva os dois desvios."),

    md("""## A frase e a decisão

A frase precisa ter **média, desvio padrão, unidade, número de postos e fonte**. Modelo:

> "Em 2025, o preço médio da gasolina nos 27 postos pesquisados em Imperatriz foi de R$ 6,35, com desvio
> padrão de R$ 0,33 (ANP, 2025)."

Escreva a sua, com uma das cidades que você escolheu."""),
    code('''#@title A frase e a decisão { display-mode: "form" }
frase = "" #@param {type:"string"}
#@markdown Em qual das duas cidades você mandaria pesquisar o preço antes de abastecer, e por quê?
decisao = "" #@param {type:"string"}
print("Frase:", frase or "ainda em branco")
print("Decisão:", decisao or "ainda em branco")'''),
    md("""## Extra. Pedir os dados a uma API

Uma **API** é um endereço que o programa consulta e que devolve os dados na hora, sem baixar arquivo à mão.
A célula pede ao Banco Central o IPCA de cada mês de 2025. Se o serviço estiver fora do ar, ela lê a cópia
guardada no repositório do livro e avisa.

Compare com os preços da gasolina: a inflação de um mês se parece com a do outro?"""),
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

Quando tudo estiver preenchido, a célula responde `Registro completo.`"""),
    code("conferir_registro()"),
    md("""**Usou um assistente de IA?** Registre abaixo o pedido que você fez e como conferiu a resposta.

*(escreva aqui)*"""),
]

if __name__ == "__main__":
    nb.gera_notebooks(4, CELULAS, destino="notebooks/capitulo-04/capitulo04.ipynb")

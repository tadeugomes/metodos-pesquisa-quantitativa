# Fontes de dados da disciplina

Este arquivo documenta as fontes de dados e também é material didático. A seção 1 apresenta os
critérios de escolha de uma fonte de dados, e a seção 2 descreve as fontes trabalhadas na disciplina. A
seção 3 registra as chamadas validadas, com a data da validação e o endereço do arquivo de contingência.

As referências a encontros e módulos correspondem ao material anterior (`slides/` e
`notebooks/encontro-NN/`). O livro usa as bases da seção 3.10 e as bases originais citadas em cada capítulo.

**Chamadas validadas em 28/09/2026.** Todos os endereços foram testados e responderam 200 nessa data. Se
uma API ficar indisponível durante a aula, o arquivo de contingência correspondente está em `dados/`, e a
célula alternativa do notebook já está escrita. O estudante faz o *upload* e executa a célula, sem editar o
código.

## 1. Critérios de escolha de uma fonte de dados (encontro 4)

Uma fonte é adequada quando **responde à pergunta de pesquisa**. O tamanho da base não garante essa
adequação. Antes de baixar os dados, a fonte deve ser avaliada pelos seis critérios abaixo, que são também o
conteúdo do slide "Mapa de fontes" e o objeto da primeira tarefa do encontro 4.

| # | Critério | Pergunta correspondente |
|---|---|---|
| 1 | **Periodicidade** | De quanto em quanto tempo a base é atualizada? Serve para o meu período? |
| 2 | **Granularidade** | A observação é a empresa, o município, a UF ou o país? |
| 3 | **Cobertura** | Quais territórios e quais anos existem de fato? |
| 4 | **Metadado** | Quem produz a base, com que metodologia, e com que política de revisão? |
| 5 | **Licença e citação** | O que posso publicar? Como cito a fonte no relatório? |
| 6 | **Acesso** | O acesso ocorre por API, por arquivo ou exige digitação? |

O critério 4 costuma ser ignorado, embora condicione o uso dos demais. Uma base sem metadado não permite
saber se a série foi recalculada, se houve quebra de metodologia ou se o número é preliminar. Sem essas
informações, a origem do número é desconhecida, e ele **não pode ser usado em um relatório**.

### 1.1 Limite de três segundos para o download

Um arquivo que demora mais de três segundos para ser baixado no Colab é inadequado para o uso em aula. Esse
critério excluiu do mapa duas fontes com conteúdo adequado:

| Fonte descartada | Motivo |
|---|---|
| RAIS (MTE) | O arquivo de vínculos da região Nordeste tem **610 MB**. A base é a principal fonte de salários do país, mas o tamanho impede o uso no laboratório |
| CAGED (MTE) | Um mês tem **55 MB**, em arquivos `.7z` que exigem descompactação antes da leitura |

As duas permanecem no mapa da seção 2 como referência. A exclusão mostra que **o volume de dados faz parte do
método**. Uma base adequada para um TCC pode ser inadequada para uma aula de quatro horas.

### 1.2 Codificação dos arquivos de cada fonte

A leitura de um CSV com a codificação errada produz textos com acentos corrompidos, sem mensagem de erro. Por
isso, o notebook **sempre** declara a codificação de modo explícito. As codificações das fontes da disciplina
são as seguintes:

| Fonte | Codificação | Separador |
|---|---|---|
| ANP (preços) | `utf-8-sig` (tem BOM) | `;` |
| ANP (processamento) | `utf-8-sig` (tem BOM) | `;` |
| ANTT | `latin-1` | `;` |
| DNIT | `utf-8-sig` (tem BOM) | `;` |
| Receita Federal (CNPJ) | `latin-1` | `;` |
| IBGE (SIDRA) | `utf-8` | `;` |
| CVM | `latin-1` | `;` |

A opção `encoding="utf-8-sig"` também funciona em arquivos UTF-8 sem BOM. Por isso, a disciplina usa essa forma
em todos os arquivos UTF-8.

## 2. Mapa das fontes

O mapa reúne oito fontes. As quatro primeiras já eram usadas pela disciplina, e as quatro últimas foram
incluídas na reformulação.

| Fonte | Base | Acesso | Conteúdo para Administração | Situação |
|---|---|---|---|---|
| IBGE | SIDRA: CEMPRE, Demografia das Empresas, PIA, PAS, PMC, PIM, PINTEC | API `sidrapy` | Demografia das empresas, produção, vendas, serviços, trabalho, renda, inovação | em uso |
| Banco Central | SGS e boletim Focus | API `python-bcb` | Juros, câmbio, inflação, crédito, inadimplência, expectativas | em uso |
| IPEA | Ipeadata | API `ipeadatapy` | Séries macroeconômicas e setoriais | em uso |
| CVM | Cadastro de companhias e DFP/ITR | CSV abertos com `pandas` | Receita, lucro, margem, endividamento por setor | em uso |
| **ANP** | SHPC (preços de revenda) e processamento de petróleo | CSV mensal, `sep=";"` | **Preço de combustível por posto no Maranhão** e produção por refinaria | **nova** |
| **ANTT** | Catálogo aberto CKAN e cadastro de operações (CIOT) | API CKAN pública, sem chave | Volume de transporte de carga por origem e destino, e procedimento de busca de uma fonte aberta | **nova** |
| **DNIT** | Catálogo aberto CKAN | API CKAN pública, sem chave | Pavimentação, pesagem, contagem de tráfego | **nova** |
| **Receita Federal** | Base CNPJ: municípios e CNAEs | WebDAV com token público de link | **Universo de municípios e catálogo de atividades**, base do plano amostral do Módulo II | **nova** |

### 2.1 Três características das fontes que exigem atenção

**O Portal Brasileiro de Dados Abertos não tem API pública.** O endereço
`dados.gov.br/api/3/action/package_search` responde **401 Unauthorized**, porque a API passou a exigir
autenticação OAuth2. A página do portal informa a exigência de cadastro no gov.br. O caso mostra que "dado
aberto" e "API pública" são conceitos diferentes. As instâncias **institucionais** do CKAN, da ANTT e do
DNIT, respondem sem chave e são usadas no material para o ensino da busca em catálogo.

**A base CNPJ usa um token público.** O token é um código de acesso, semelhante a uma senha. O endereço da
Receita é um WebDAV do Nextcloud que aceita um token de compartilhamento público, sem cadastro e sem escopo por
órgão. Em pandas:

```python
import base64, requests
url = "https://arquivos.receitafederal.gov.br/public.php/webdav/2026-09/Municipios.zip"
r = requests.get(url, auth=("YggdBLfdninEJX9", ""), timeout=300)
```

Sem o `auth`, a resposta é 401. O material usa o caso como exemplo de **transparência e ética de dados**
(seção 2.2 do plano). Mesmo com acesso público, o uso registra a fonte, respeita a licença e não redistribui o
arquivo bruto sem citar a origem.

**A tabela de municípios da Receita não tem acento.** São 5.572 linhas, em caixa alta e sem acentuação, e
`SAO LUIS` tem o código `0921`. O caso mostra que **o código é o identificador, e o nome é o rótulo**. O
Módulo II começa por essa distinção entre código de município, código IBGE e nome do município.

### 2.2 Mudança de endereço do Ipeadata

O domínio antigo, `ipeadata.ipea.gov.br`, **deixou de existir** (NXDOMAIN confirmado). O endereço
atual é `https://ipeadata.gov.br/api/odata4/`, usado pela versão atualizada da biblioteca `ipeadatapy`. Os
códigos de série **também mudaram**, e as antigas séries `DSEX*` de câmbio foram extintas. Os códigos validados
são os seguintes:

| Série | Código | Formato |
|---|---|---|
| Selic acumulada no mês | `BM12_TJOVER12` | mensal, 633 obs., até 2026-09 |
| Selic fixada pelo Copom | `BM366_TJOVER366` | diária, 11.047 obs. |
| Over nominal anual | `PAN_TJOVER` | anual |
| Câmbio comercial venda, média | `BM_ERV` | mensal, 84 obs. |
| Câmbio comercial venda, fim do período | `BM_ERVF` | mensal, 84 obs., última obs. em 2025-01 |

A série `BM_ERVF`, usada no encontro 4, **termina em janeiro de 2025**. Para o câmbio diário, o material usa a
série 1 do SGS (Banco Central), atualizada todos os dias.

## 3. Chamadas validadas

Data de validação de todas as chamadas: **28/09/2026**. A coluna "Contingência" indica o arquivo de `dados/` a
ser usado se a chamada falhar durante a aula.

### 3.1 IBGE: SIDRA (biblioteca `sidrapy`)

> ⚠️ **A biblioteca mudou, e os notebooks antigos apresentam erro.** A versão atual devolve um
> `DataFrame` direto de `sidrapy.get_table(...)`. As versões anteriores exigiam
> `.to_dataframe()` sobre o objeto da tabela, forma usada nos notebooks dos encontros 1 a 4.
> A chamada compatível com as duas versões é:
>
> ```python
> tabela = sidrapy.get_table(...)
> if hasattr(tabela, "to_dataframe"):
>     tabela = tabela.to_dataframe()
> ```
>
> A função `get_table` exige `ibge_territorial_code` como argumento **nomeado e obrigatório**:
> `sidrapy.get_table(table_code="9582", territorial_level="3", ibge_territorial_code="21", ...)`.

| Encontro | Tabela | Conteúdo | Parâmetros validados | Contingência |
|---|---|---|---|---|
| 1 | 9582 (CEMPRE) | Empresas por seção CNAE 2.0 | `variable="2585"`, `classifications={"12762": "all"}`, N1 (Brasil) e N3/21 (MA), `period="last"` | `cempre_brasil.csv`, `cempre_maranhao.csv` |
| 2 | 9949 (Demografia das Empresas) | Nascimentos e taxas de sobrevivência (1, 2, 3 anos) por seção CNAE e faixa de pessoal assalariado | `variable="all"`, `classifications={"12762": "all", "370": "all"}`, N1, `period="all"` (2017–2021) | `demografia_sobrevivencia_empresas.csv` |
| 3 | 2325 (PAS) | Dados gerais das empresas de alojamento e alimentação | `variable="all"`, N1, `period="last"` | `pas_dados_gerais_alojamento_alimentacao.csv` |
| 3 | 8882 (PMC) | Volume de vendas do varejo por atividade (2022=100) | `variable="7169"`, `classifications={"11046": "all"}`, N1, `period="last 24"` | `pmc_volume_vendas_atividades.csv` |

A tabela 9582 também aceita N6 (município), o que permite exemplos com São Luís. A 9949 existe apenas para o
Brasil (N1). **Atenção:** na 9582/MA, algumas seções CNAE vêm sem valor divulgado e são convertidas em `NaN`.
Os notebooks que calculam pesos de sorteio descartam essas linhas com `.notna()` antes de usar as proporções.

#### 3.1.1 Dois erros frequentes no uso da tabela 9949 (encontro 2)

| Causa do erro | Mensagem | Tratamento no material |
|---|---|---|
| O código de variável `2595` não existe mais | `ValueError: Parâmetro V (Variável) com código 2595 inexistente` | O notebook pede `variable="all"` e escolhe a variável no pandas, pelo nome |
| A tabela **não aceita N3** | `ValueError: Parâmetro N3 (Nível territorial) incompatível` | Usa N1 (Brasil), única cobertura da tabela |

As variáveis disponíveis na 9949 são o número de nascimentos de empresas empregadoras e as taxas de
sobrevivência de 1 a 5 anos. As faixas de pessoal assalariado são **três, ordenadas**: `1 a 9 pessoas`,
`10 a 49 pessoas` e `50 ou mais pessoas`. A ordem define a variável como **ordinal** e permite o cálculo da
frequência acumulada, ensinada no bloco de estatística do encontro 2.

#### 3.1.2 Números usados no encontro 2

A tabela traz um exemplo real de cada nível de mensuração, com os valores esperados pela função `conferir`:

| Nível | Base | Recorte | Números |
|---|---|---|---|
| **Nominal** | CEMPRE 9582 | Brasil, 20 seções da CNAE | **10.607.110 empresas**, com comércio (G) = 2.908.372 = **27,42%** |
| **Ordinal** | Demografia 9949 | Brasil, 2021 | **337.330 nascimentos**: 1 a 9 = 313.749 = **93,01%**, 10 a 49 = 21.374 = **6,34%**, 50+ = 2.207 = **0,65%**, acumulada até 49 = **99,35%** |
| **Razão** | PAS 2325 | Brasil, último ano disponível | **281.133 empresas**, **1.420.230 pessoas** e R$ 22.816.407 mil de receita |
| **Intervalo** | não se aplica | não se aplica | **Não existe exemplo oficial** nas bases usadas. O exemplo do material é uma escala de satisfação de 0 a 10 |

**A tabela 2325 da PAS devolve 2001** com `period="last"`. Esse é o último ano com dados na tabela e difere do
ano mais recente do calendário. O material declara o ano, porque *“último disponível” e “mais recente” têm
significados diferentes*, e o leitor precisa dessa informação.

**Contingências limpas do encontro 2:** `cempre_secoes_cnae_brasil.csv` (20 linhas: letra,
atividade, pct, Valor), `demografia_nascimentos_por_faixa.csv` (3 linhas: faixa, nascimentos,
pct, pct_acumulado), `pas_alojamento_alimentacao.csv` (4 linhas: variável, unidade, valor, ano).

> As cópias antigas do repositório (`cempre_brasil.csv`, `demografia_sobrevivencia_empresas.csv`,
> `pas_dados_gerais_alojamento_alimentacao.csv`, `pmc_volume_vendas_atividades.csv`) são extrações
> brutas do SIDRA. Elas trazem a linha de cabeçalho do SIDRA **como dado**, códigos em vez de nomes e
> todos os anos no mesmo arquivo. Servem de contingência técnica, mas são de leitura difícil para uma turma
> que não programa. As cópias novas têm uma variável por arquivo, com nome legível.

#### 3.1.3 Indisponibilidade da PMC

> ⚠️ **As tabelas 8880, 8881 e 8882 da PMC devolvem `..` em todas as linhas**, tanto na chamada
> direta em 28/09/2026 quanto na cópia de contingência do repositório. O símbolo `..` é a notação do IBGE
> para “sem valor disponível”, e a conversão resulta em uma coluna inteira de `NaN`.

O material **deixou de usar a PMC**. O bloco de estatística do encontro 3 passou a usar as séries do SGS, que
respondem de forma estável e são adequadas ao conteúdo (média, mediana e efeito de um valor extremo). A tabela
8882 permanece no mapa como fonte de *volume de vendas* e deve ser revalidada antes de novo uso. Se o `..`
persistir, a causa é a indisponibilidade da fonte.

**Números validados da 9582, corte de 28/09/2026** (20 seções, sem a linha "Total"). São os valores esperados
pela função `conferir` do encontro 1 e os números dos slides do bloco de estatística do mesmo encontro:

| Recorte | Total de empresas | Comércio (G) | Participação |
|---|---|---|---|
| Brasil (N1) | 10.607.110 | 2.908.372 | 27,42% |
| Maranhão (N3/21) | 168.098 | 69.518 | 41,36% |

A diferença entre 41,36% e 27,42% é de **13,94 pontos percentuais**. A expressão "51% maior" descreve a
diferença relativa, que é outra medida. O exemplo corresponde ao item 8 do bloco de estatística do encontro 1
(ponto percentual) e reaparece no Módulo III.

**A base é atualizada todo ano.** Se a conferência indicar `[X]` em um número que antes coincidia, a explicação
provável é uma divulgação nova. Nesse caso, copie o número novo, anote o ano e prossiga. O número válido é o
resultado da execução do código.

### 3.2 ANP: preços de revenda (SHPC)

Ciclo de 12 downloads, um por mês do ano:

```python
BASE = ("https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/"
        "shpc/dsan/2025/precos-gasolina-etanol-%02d.csv")
bruto = pd.read_csv(BASE % mes, sep=";", encoding="utf-8-sig", decimal=",")
```

| Verificação | Resultado |
|---|---|
| Padrão de 2025 | `dsan/2025/precos-gasolina-etanol-MM.csv`, 12 arquivos, todos 200 |
| **Atenção** | **Em 2026 a ANP mudou o padrão de nome dos arquivos**, e `dsan/2026/precos-...-01.csv` responde 404. Os arquivos existem como `dsan/2026/MM-dados-abertos-precos-...csv`, com nomes inconsistentes entre si |
| Separador / codificação | `;` / `utf-8-sig`, decimal vírgula, data `DD/MM/AAAA` |
| Colunas (16) | `Regiao - Sigla`, `Estado - Sigla`, `Municipio`, `Revenda`, `CNPJ da Revenda`, endereço, `Bairro`, `Cep`, `Produto`, `Data da Coleta`, `Valor de Venda`, `Valor de Compra`, `Unidade de Medida`, `Bandeira` |
| Recorte MA | 10.641 linhas posto-mês, 11 municípios, 3 produtos (gasolina, gasolina aditivada, etanol) |
| **Defeito de qualidade** | A coluna `Valor de Compra` está **inteiramente vazia** nas 12 planilhas, e `Valor de Venda` é lida como texto (`6,29`) sem a opção `decimal=","`. É o exemplo de defeito de qualidade do encontro 4 |

Preço médio de venda no Maranhão em 2025, usado no exemplo resolvido do encontro 4:

| Produto | Coletas | Média (R$) | Mediana (R$) | Mínimo | Máximo |
|---|---|---|---|---|---|
| Gasolina | 4.816 | 6,13 | 6,08 | 5,37 | 7,19 |
| Gasolina aditivada | 2.964 | 6,25 | 6,19 | 5,45 | 7,37 |
| Etanol | 2.861 | 4,94 | 4,89 | 4,18 | 5,79 |

A média é maior que a mediana nos três produtos. A distribuição tem cauda à direita, porque os postos com preços
mais altos elevam a média. O caso é o exemplo dos itens 7 (efeito do valor extremo) e 8 (média próxima da
mediana como indício de simetria) do bloco de estatística do encontro 4.

**Contingência:** `anp_precos_revenda_ma_2025.csv` (10.641 linhas, já recortado para MA, colunas
em `snake_case` sem acento).

### 3.3 ANP: processamento de petróleo

```python
url = ("https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/"
       "pppd/processamento-petroleo-m3-1990-2025.csv")
df = pd.read_csv(url, sep=";", encoding="utf-8-sig", decimal=",")
```

A série tem 23.367 linhas, de 1990 a 2025, com periodicidade mensal, por refinaria e por UF, e reúne 21
refinarias em 10 UFs. **O Maranhão não tem refinaria**, porque Itaqui é um terminal de transferência. A série
serve para o exercício comparativo entre UFs, sem recorte local. Os metadados estão em PDF:
`.../arquivos/pppd/metadados-processamento-petroleo.pdf` (responde 200 a `GET` e não responde a `HEAD`).

**Contingência:** `anp_processamento_petroleo_1990_2025.csv`.

### 3.4 ANTT e DNIT: busca em catálogo CKAN

O material usa a **busca** em catálogo para ensinar como localizar uma fonte aberta. Os dados dos conjuntos
encontrados não são usados.

```python
import requests
r = requests.get("https://dados.antt.gov.br/api/3/action/package_search",
                 params={"q": "carga", "rows": 20, "fq": "res_format:CSV"}, timeout=60)
dados = r.json()
print(dados["success"], dados["result"]["count"])
for p in dados["result"]["results"]:
    for rec in p["resources"]:
        print(p["title"], "|", rec["name"], "|", rec["format"], "|", rec["url"])
```

| Verificação | ANTT | DNIT |
|---|---|---|
| Endpoint | `https://dados.antt.gov.br/api/3/action/...` | `https://servicos.dnit.gov.br/dadosabertos/api/3/action/...` |
| `status_show` | 200 (CKAN 2.8.3) | 200 (CKAN 2.9.2) |
| Autenticação | **nenhuma** | **nenhuma** |
| Conjuntos com CSV | 258 recursos no recorte "carga" | 7 conjuntos |
| Codificação dos CSV | `latin-1`, `sep=";"`, tudo entre aspas | `utf-8-sig`, `sep=";"`, tudo entre aspas |

Para a ANTT, o conjunto mais adequado ao ensino é o **CIOT** (Cadastro Identificador da Operação de Transporte),
com município e UF de origem e de destino e 32 MB por competência. O dicionário de dados está em PDF, no próprio
conjunto.

**Contingência:** `antt_catalogo_carga.csv`, com 473 recursos (título, formato, data da última atualização e
URL). A lista de recursos comprova o funcionamento da chamada.

### 3.5 Receita Federal: base CNPJ

| Verificação | Resultado |
|---|---|
| Endereço | `https://arquivos.receitafederal.gov.br/public.php/webdav/AAAA-MM/Arquivo.zip` |
| Autenticação | token público de link, sem cadastro: `auth=("YggdBLfdninEJX9", "")`. Sem ele, **401** |
| Endereço antigo | `dadosabertos.rfb.gov.br` e `ftp://200.160.2.3/ras/` estão **desativados** |
| Separador / codificação | `;` com tudo entre aspas duplas / **`latin-1`** |
| `Municipios.zip` | 43.443 bytes, membro `F.K03200$Z.D60912.MUNICCSV`, **5.572 municípios** |
| `Cnaes.zip` | 22.078 bytes, membro `F.K03200$Z.D60912.CNAECSV`, **1.359 atividades** |
| Metadado | `https://www.gov.br/receitafederal/dados/cnpj-metadados.pdf` |

Leitura de uma tabela de dois campos, como o notebook faz:

```python
with zipfile.ZipFile(io.BytesIO(bruto)) as z:
    with z.open(z.namelist()[0]) as fh:
        tabela = pd.read_csv(fh, sep=";", encoding="latin-1", dtype=str,
                             names=["codigo", "nome"])
```

**Contingência:** `rf_cnpj_municipios.csv`, `rf_cnpj_cnaes.csv`.

**Tamanho dos arquivos:** `Estabelecimentos0.zip` tem **2,24 GB**, e `Simples.zip`, 308 MB. Os dois são
inadequados para o uso em aula. Para o Módulo II, as duas tabelas pequenas são suficientes, porque contêm o
universo de municípios e o catálogo de atividades exigidos pelo plano amostral.

### 3.6 Banco Central: SGS (biblioteca `python-bcb`)

| Série | Código | Última observação validada |
|---|---|---|
| Meta Selic (% a.a.) | 432 | 14,00 |
| Câmbio R$/US$ venda (diária) | 1 | 5,12 |
| IPCA variação mensal (%) | 433 | 0,16 |
| Saldo de crédito a PJ (R$ milhões) | 20543 | 1.622.606 |
| Inadimplência da carteira PJ (%) | 21086 | 4,00 |

**Contingência:** `bcb_series_contexto.csv`.

#### 3.6.1 Substituição do `python-bcb` pela URL da API

> ⚠️ **A biblioteca `python-bcb` não tem mais a classe `SGS`.** A versão instalada exporta
> `Expectativas`, `TaxaJuros`, `PTAX`, `ODataAPI` e outras classes. Os notebooks antigos (encontros 4, 10
> e 13) importam `SGS` e apresentam erro.

O material usa a **API do SGS por URL direta**, sem biblioteca:

```python
url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json"
# devolve [{"data": "01/08/2026", "valor": "0.44"}, ...]
```

O procedimento tem três vantagens didáticas. A chamada fica **visível no código**, com o pedido e a resposta. A
instalação de bibliotecas é dispensada. O retorno em JSON exige a conversão da coluna de data no formato
brasileiro `DD/MM/AAAA`, etapa que faz parte do conteúdo.

| Série | Código | Validação de 28/09/2026 |
|---|---|---|
| IPCA, variação mensal (%) | 433 | funciona, com 36 meses, 2023-09 a 2026-08 |
| Inadimplência da carteira PJ (%) | 21086 | funciona, com 36 meses, 2023-08 a 2026-07 |
| Saldo de crédito a PJ (R$ milhões) | 20543 | funciona, com 36 meses |
| Meta da taxa Selic (% a.a.) | 432 | **falha com HTTP 406** em 28/09/2026 |
| Taxa de câmbio, venda (R$/US$) | 1 | **falha com HTTP 406** em 28/09/2026 |

As duas séries que falham estão entre as mais solicitadas, e a causa provável é um limite de requisições. **O
material passou a usar 433 e 21086**, que respondem de forma estável e atendem ao conteúdo dos encontros 3 e 4. A
API também devolve **502** ocasionalmente. O notebook do encontro 3 repete a chamada até três vezes antes de
encerrar, procedimento comum no uso de APIs.

**Contingência dos encontros 2 e 3:** `bcb_ipca_mensal.csv`, `bcb_inadimplencia_pj.csv`,
`bcb_credito_pj.csv` (36 linhas cada, coluna `data` no formato `AAAA-MM`).

#### 3.6.2 Números usados nos encontros 3 e 4

As séries têm 36 meses e foram calculadas com o mesmo procedimento do notebook do encontro 3. São os valores
esperados pela função `conferir`:

| Série | n | Média | Mediana | Mínimo | Máximo |
|---|---|---|---|---|---|
| IPCA mensal (433) | 36 | **0,37** | **0,35** | −0,32 | 1,31 (fev/2025) |
| Inadimplência PJ (21086) | 36 | **3,54** | **3,53** | 2,77 | 4,19 (jul/2026) |

O bloco de estatística do encontro 3 usa os seis primeiros meses do IPCA: **0,26 · 0,24 · 0,28 · 0,56 · 0,42 ·
0,83** (média de 0,4317 e mediana de 0,35). Com o acréscimo do valor 1,31, a média passa a **0,5571**, um aumento
de 0,1255, e a mediana passa a **0,42**. Um único valor extremo desloca a média mais do que a mediana.

### 3.7 Ipeadata (biblioteca `ipeadatapy`)

Os códigos estão na seção 2.2. A assinatura da biblioteca mudou, e a chamada correta é posicional:

```python
import ipeadatapy
ts = ipeadatapy.timeseries("BM12_TJOVER12")   # 633 observações mensais
catalogo = ipeadatapy.list_series()            # 3.606 séries, colunas CODE e NAME
```

**Contingência:** `ipeadata_selic_overnight.csv`.

### 3.8 CVM: dados abertos

| Fonte | URL validada | Conteúdo |
|---|---|---|
| Cadastro de companhias | `https://dados.cvm.gov.br/dados/CIA_ABERTA/CAD/DADOS/cad_cia_aberta.csv` | CD_CVM, denominação, setor (`SETOR_ATIV`) e situação, com `sep=";"` e `encoding="latin-1"` |
| DFP 2024 (zip ~13 MB) | `https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/DFP/DADOS/dfp_cia_aberta_2024.zip` | Contém `dfp_cia_aberta_DRE_con_2024.csv` (DRE consolidada) |

Contas usadas: `3.01` (receita) e `3.11` (lucro líquido), filtrando `ORDEM_EXERC == "ÚLTIMO"`.
**Contingência:** `cvm_dre_2024.csv` (451 companhias com receita, lucro, margem e setor,
deduplicado por CD_CVM).

### 3.9 Base de People Analytics (estudo de caso, não é uma das oito fontes)

**Esta base não faz parte das oito fontes da disciplina.** Ela não tem API, não é dado público brasileiro e não
serve ao plano amostral do Módulo II. O registro neste arquivo decorre da presença da base em `dados/`, porque
todo arquivo do repositório deve ter a origem declarada. A base é usada em um estudo de caso de People Analytics,
como exemplo de aplicação da regressão logística a dados organizacionais.

| Verificação | Resultado |
|---|---|
| Arquivo | `dados/people_analytics_rh.csv`, 4,3 MB |
| Origem | *IBM HR Analytics Employee Attrition & Performance*, base sintética criada por cientistas de dados da IBM para ensino, com **1.470** funcionários. O arquivo deste repositório é uma **versão ampliada** dela, que circula como material de treinamento em cursos de análise de dados |
| Separador / codificação | `,` com os campos de texto entre aspas duplas / ASCII (lê sem `encoding` ou com `utf-8`) |
| Decimal | ponto (as 21 colunas numéricas são inteiras) |
| Dimensões | 23.058 linhas × 30 colunas |
| Unidade de análise | o funcionário |
| Variável dependente | `Attrition`, com três níveis: `Current employee` (19.370), `Voluntary Resignation` (3.601), `Termination` (87) |
| Valores ausentes | **nenhum**, em nenhuma das 30 colunas |
| Nome de coluna com espaço | `Employee Source` exige `df["Employee Source"]` e causa erro em fórmulas de modelo. O notebook renomeia a coluna para `EmployeeSource` |
| Verificado em | **11/11/2026** |

**Dois defeitos de qualidade com uso didático:**

| Defeito | Tamanho | Conteúdo ensinado |
|---|---|---|
| **Linhas inteiramente repetidas** | **14.882 de 23.058 (64,5%)**, com 8.176 distintas | A base tem cerca de 8 mil perfis distintos, replicados até 23 mil linhas. A duplicata entre treino e teste é vazamento, e o efeito **depende da flexibilidade do modelo**: nulo na regressão logística e acerto perfeito, nas linhas copiadas, em uma árvore sem poda |
| **Coluna derivada apresentada como dado** | `AgeStartedWorking` é igual a `Age − TotalWorkingYears` em 100% das linhas | Colinearidade perfeita, que impede a inclusão das três no mesmo modelo. Assim como a coluna `Valor de Compra` vazia da ANP (seção 3.2), o defeito é identificado na conferência dos dados, antes da modelagem |

A inexistência de valores ausentes, a aprovação nas sete checagens de consistência interna e os 64,5% de repetição
indicam uma **base tratada e sintetizada**. Dados reais de RH não têm esse comportamento, e o relatório deve
informar essa característica.

**Licença e uso.** A base é sintética, de uso educacional e sem dados de pessoas reais. Por isso, o *arquivo* não
está sujeito à LGPD. A discussão de LGPD do notebook trata de projetos com dados reais de funcionários.

**Onde é usada:** [notebooks/people-analytics/people_analytics_rotatividade.ipynb](../notebooks/people-analytics/people_analytics_rotatividade.ipynb).
O notebook tenta carregar o arquivo, em ordem, pelo caminho local, pela URL *raw* deste repositório e por
*upload* manual. Por isso, funciona no Colab sem preparação.

### 3.10 Bases derivadas, usadas no livro

As bases são geradas por `python dados/gerar_bases_do_livro.py`, a partir dos arquivos oficiais acima. Elas não devem
ser editadas manualmente.

| Arquivo | Linhas | O que é cada linha | Origem |
|---|---|---|---|
| `rede_12_lojas.csv` | 12 | Uma loja | **Fictícia.** Base pequena, criada para o livro |
| `postos_gasolina_ma_2025.csv` | 236 | Um posto, com o preço médio da gasolina comum em 2025 | `anp_precos_revenda_ma_2025.csv` |
| `amostra_30_postos.csv` | 30 | Um posto sorteado entre os 236, com semente fixa | `postos_gasolina_ma_2025.csv` |
| `gasolina_etanol_148_postos.csv` | 148 | Um posto que vende os dois combustíveis, com o preço médio de cada um | `anp_precos_revenda_ma_2025.csv` |
| `cvm_receita_2024.csv` | 449 | Uma companhia aberta, com receita e lucro em bilhões de reais | `cvm_dre_2024.csv` |

**Diferença entre coleta e posto.** Na base da ANP, cada linha é uma coleta de preço, e o mesmo posto aparece várias
vezes. O livro usa sempre o preço médio de cada posto. Por isso, a média da gasolina é de R$ 5,97 no livro. A
média das 4.816 coletas, usada no material anterior, é de R$ 6,13.

## 4. Fontes consultadas e não usadas, com o motivo

O registro das fontes excluídas faz parte do material, porque mostra ao estudante que a escolha da fonte segue
critérios e exige pesquisa.

| Fonte | Motivo da exclusão |
|---|---|
| Portal Brasileiro de Dados Abertos (API) | A API exige autenticação OAuth2 desde 2026 e responde 401 sem cadastro. O portal continua útil para a **busca manual** |
| Ministério da Saúde (API DEMAS) | A API responde 200, mas `/cnes/estabelecimentos?uf=MA` devolve **20 linhas** e `/assistencia-a-saude/hospitais-e-leitos` devolve 5 para o MA. As respostas são amostras do cadastro, e o Maranhão tem cerca de 9 mil estabelecimentos de saúde |
| MTE (RAIS e CAGED) | O FTP `ftp://ftp.mtps.gov.br/pdet/microdados/` está ativo, com a RAIS até 2025 e o novo CAGED até julho de 2026. O tamanho dos arquivos (610 MB e 55 MB) impede o uso no laboratório |
| Base dos Dados | Reúne Sidra, CVM e MTE em SQL e é adequada para o TCC, mas exige credencial e conta. Está indicada no mapa como ferramenta do estudante |
| IBGE SIDRA (PNAD Contínua, DOM) | Tem API e conteúdo adequado. Fica reservada para o projeto individual, que exige variáveis de renda e de trabalho |

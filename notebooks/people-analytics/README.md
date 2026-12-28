# People Analytics: estudo de caso de rotatividade voluntária

Estudo de caso de People Analytics em Python/Jupyter, detalhado item a item, sobre a pergunta:
**que fatores estão associados ao pedido de demissão, e que decisões de gestão eles orientam?**

> **Definição do termo.** A variável da base se chama `Attrition`, falso cognato de "atrito". Em gestão
> de pessoas, *attrition* significa **perda de pessoal**. O material usa **rotatividade** para o tema,
> **saída voluntária** para o evento modelado e **taxa de saída voluntária** para a medida. A seção
> 1.4 do notebook apresenta essas definições.

O notebook tem **237 células** e percorre todas as etapas da análise, da descrição de uma coluna à
decisão de gestão. As seções das Partes 7 e 8 seguem a mesma estrutura, em quatro blocos:

1. **Conceito estatístico**, com a definição do conceito aplicado.
2. **Gráfico ou medida**, com as condições de uso e as limitações.
3. **Código**, com comentários.
4. **Interpretação**, com o resultado, o achado e o limite da conclusão.

O estudo apresenta o código como operacionalização de cada elemento da análise e dispensa conhecimento
prévio de programação.

## Doze pedidos ao assistente de IA

O notebook traz **doze pedidos prontos** para o assistente (o Gemini, no painel do Colab, ou outro), nos
três modos de uso da disciplina. Uma célula imprime cada pedido, com o cartão de contexto da base, o
código atual, as exigências e a **lista de verificação** da resposta.

| Modo | Atividade do estudante | Seções |
|---|---|---|
| **Encomenda** | Pede uma alteração no código e confere o resultado: cor, legenda, rótulos, marcas da média, cor por grupo, painéis reunidos em um gráfico | 7.1, 7.9, 7.12, 7.14, 8.2, 8.15, 9.8, 10.4, 11.2 |
| **Pergunta** | Pede a interpretação de um resultado, com o contexto incluído no pedido | 8.11, 9.4 |
| **Interpretação de um resultado errado** | Recebe uma afirmação **falsa** sobre equidade salarial e usa a IA para refutá-la | 7.11 |

Os pedidos seguem a regra da disciplina: **a IA explica, o código calcula e o estudante confere e
escreve.** Todo número do relatório tem origem em código executado e conferido. A seção 13.4 traz a
tabela de registro do uso de IA, exigida pelo programa.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [people_analytics_rotatividade.ipynb](people_analytics_rotatividade.ipynb) | Notebook, com todas as saídas executadas |
| `../../dados/people_analytics_rh.csv` | Base com 23.058 registros e 30 variáveis |
| `relatorio_people_analytics.pdf` | Relatório executivo de 6 páginas, **gerado pela Parte 14** na execução do notebook. O arquivo não é versionado |
| `people_analytics_rotatividade.html` | Notebook completo em HTML autocontido, para impressão em PDF, **gerado pela seção 14.2**. O arquivo é opcional e não é versionado |

## Como abrir

**No Colab:**

```
https://colab.research.google.com/github/tadeugomes/metodos-pesquisa-quantitativa/blob/main/notebooks/people-analytics/people_analytics_rotatividade.ipynb
```

O notebook baixa a base do repositório. Se o download falhar, ele solicita o envio do CSV. Todas as
bibliotecas usadas já estão instaladas no Colab.

**Em outro computador**, a partir da raiz do repositório:

```bash
jupyter lab notebooks/people-analytics/people_analytics_rotatividade.ipynb
```

A execução requer `pandas`, `numpy`, `matplotlib`, `seaborn`, `statsmodels` e `scikit-learn`.

## Estrutura

| Parte | Conteúdo |
|---|---|
| 0 | Uso do People Analytics nas empresas: vantagens, níveis de análise, o caso Google, limites |
| 1 | Operacionalização da pergunta de gestão e distinção entre variáveis conhecidas antes e depois da contratação |
| 2 | Função de cada biblioteca e diferença entre inferência e predição |
| 3 | Carga dos dados e dicionário das 30 variáveis |
| 4 | Inspeção e limpeza: tipos, ausentes, duplicatas, escalas Likert, consistência interna |
| 5 | Engenharia de atributos e proporções iniciais sobre o quadro |
| 6 | Recorte analítico: demissão voluntária e desligamento, e taxa global de referência |
| 7 | **Análise univariada em 15 seções**: frequência, distribuição, assimetria, elementos do boxplot, correlação |
| 8 | **Análise bivariada em 18 seções**, variável por variável, com taxa, n e intervalo de confiança, e demonstração do confundimento |
| 9 | **Regressão logística em seis versões**, com uma decisão por versão: razões de chances, VIF, treino e teste, duplicatas, bloco de gestão, ponto de corte e lista de prioridade |
| 10 | Árvore de decisão, diagnóstico de vazamento e comparação de modelos |
| 11 | Do modelo à decisão de RH: ações, custo da rotatividade, limites éticos e LGPD |
| 12 | Catorze erros frequentes e decisões que os evitam |
| 13 | Síntese, 11 exercícios em três níveis, referências e registro do uso de IA |
| 14 | **Exportação do relatório**: notebook em PDF, conversão por código e relatório executivo de 6 páginas gerado por `PdfPages` |

## Observações sobre a base

- A base tem 23.058 registros, dos quais **64,5% são linhas inteiramente repetidas** (8.176 distintas).
  É uma versão ampliada da base clássica IBM HR Analytics (1.470 funcionários). O notebook quantifica as
  repetições e mede o seu efeito na modelagem.
- A base não tem valores ausentes e passa em todas as verificações de consistência interna, o que indica
  tratamento ou síntese antes da distribuição.
- `Attrition` tem três categorias: permanência, demissão voluntária e desligamento pela empresa. O
  estudo modela a **demissão voluntária** (taxa global de 15,7%).

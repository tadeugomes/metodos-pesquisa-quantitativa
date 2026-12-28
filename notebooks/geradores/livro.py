# -*- coding: utf-8 -*-
"""Peças comuns aos notebooks do livro: preparação, previsão, resultado e conferência final."""
import nb_helper as nb

UTIL = {"tipo": "util"}


def md(texto):
    return {"tipo": "md", "texto": texto.strip("\n")}


def code(texto):
    return {"tipo": "code", "texto": texto.strip("\n")}


def campos(titulo, itens):
    """Formulário do Colab: itens = [(variável, pergunta)]."""
    linhas = [f'#@title {titulo} {{ display-mode: "form" }}']
    for var, pergunta in itens:
        linhas += [f"#@markdown {pergunta}", f'{var} = "" #@param {{type:"string"}}']
    linhas += [f'print("{var}:", {var} or "ainda em branco")' for var, _ in itens]
    return code("\n".join(linhas))


def previsao(n, pergunta):
    return campos(f"Teste {n}: previsão", [(f"previ_{n}", f"{pergunta} **Registre a resposta antes de executar o teste.**")])


def visto(n, pedido):
    return campos(f"Teste {n}: resultado observado", [(f"vi_{n}", pedido)])


def preparar(arquivos, extra=""):
    """arquivos: {variável: nome do CSV em dados/}."""
    leitura = "\n".join(f'{var} = pd.read_csv(ORIGEM + "{nome}")' for var, nome in arquivos.items())
    primeiro = next(iter(arquivos.values()))
    return code(f'''import os
import numpy as np
import pandas as pd

# os arquivos vêm do repositório do livro ou da pasta dados/, quando ela existe
ORIGEM = "dados/" if os.path.exists("dados/{primeiro}") else (
    "https://raw.githubusercontent.com/tadeugomes/metodos-pesquisa-quantitativa/main/dados/")
{leitura}
{extra}

def br(valor, casas=0):
    """Número escrito à brasileira: 1.234,5."""
    return f"{{valor:,.{{casas}}f}}".replace(",", "_").replace(".", ",").replace("_", ".")


def conferir_registro(*nomes):
    faltam = [n for n in nomes if not str(globals().get(n, "")).strip()]
    print("Registro completo." if not faltam else "Falta preencher: " + ", ".join(faltam))


print({", ".join(f'"{var}:", len({var}), "linhas"' for var in arquivos)}, sep="  ")''')


def abertura(numero, titulo, testes, palavras):
    tabela = "\n".join(f"| {a} | {b} |" for a, b in palavras)
    return [md(f"""# Atividade {numero}: {titulo}

A atividade não exige programação. Em cada um dos {testes} testes, siga estas etapas:

1. Registre a previsão no campo e execute a célula.
2. Execute o teste e leia o resultado.
3. Escreva o resultado observado, com o número.

Execute as células na ordem em que aparecem (`Shift+Enter`). O notebook já contém os resultados salvos. Por isso, registre a previsão antes de consultar a saída de cada teste.

| Termo | Definição |
|---|---|
{tabela}"""), md("## Preparação\n\nExecute as duas células, sem alterar o conteúdo."), UTIL]


def fecho(modelo, pergunta, testes):
    nomes = [f"{p}_{i}" for i in range(1, testes + 1) for p in ("previ", "vi")] + ["frase", "decisao"]
    return [md(f"## Frase do relatório e decisão de gestão\n\nModelo:\n\n> {modelo}\n\nEscreva a frase com um dos resultados observados nos testes."),
            campos("Frase do relatório e decisão de gestão", [("frase", "Escreva a frase do relatório."), ("decisao", pergunta)]),
            md("## Conferência final\n\nCom todos os campos preenchidos, a célula responde `Registro completo.`"),
            code("conferir_registro(" + ", ".join(f'"{n}"' for n in nomes) + ")"),
            md("**Registro do uso de IA.** Se você usou um assistente de IA, registre o pedido enviado e o procedimento de verificação da resposta.\n\n*(escreva aqui)*")]


def gerar(numero, celulas, nome=None):
    nome = nome or f"capitulo-{numero:02d}/capitulo{numero:02d}"
    nb.gera_notebooks(numero, celulas, destino=f"notebooks/{nome}.ipynb")

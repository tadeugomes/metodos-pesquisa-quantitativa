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
    return campos(f"Teste {n}: a sua previsão", [(f"previ_{n}", f"{pergunta} **Escreva antes de executar o teste.**")])


def visto(n, pedido):
    return campos(f"Teste {n}: o que você viu", [(f"vi_{n}", pedido)])


def preparar(arquivos, extra=""):
    """arquivos: {variável: nome do CSV em dados/}."""
    leitura = "\n".join(f'{var} = pd.read_csv(ORIGEM + "{nome}")' for var, nome in arquivos.items())
    primeiro = next(iter(arquivos.values()))
    return code(f'''import os
import numpy as np
import pandas as pd

# os arquivos vêm do repositório do livro; se já estiverem na pasta, são lidos dali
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
    return [md(f"""# Capítulo {numero}. {titulo}

**Atividade prática.** Você não vai escrever código. Em cada um dos {testes} testes:

1. escreva a sua **previsão** no campo e execute a célula;
2. **execute** o teste e leia o resultado;
3. escreva **o que viu**, com o número.

Execute de cima para baixo (`Shift+Enter`). Os resultados já vêm salvos: faça a previsão antes de olhar.

| Palavra | O que quer dizer |
|---|---|
{tabela}"""), md("## Preparação\n\nExecute as duas células. Não é preciso mudar nada nelas."), UTIL]


def fecho(modelo, pergunta, testes):
    nomes = [f"{p}_{i}" for i in range(1, testes + 1) for p in ("previ", "vi")] + ["frase", "decisao"]
    return [md(f"## A frase e a decisão\n\nModelo:\n\n> {modelo}\n\nEscreva a sua, com um dos resultados que você viu."),
            campos("A frase e a decisão", [("frase", "Escreva a frase do relatório."), ("decisao", pergunta)]),
            md("## Conferência final\n\nQuando tudo estiver preenchido, a célula responde `Registro completo.`"),
            code("conferir_registro(" + ", ".join(f'"{n}"' for n in nomes) + ")"),
            md("**Usou um assistente de IA?** Registre abaixo o pedido que você fez e como conferiu a resposta.\n\n*(escreva aqui)*")]


def gerar(numero, celulas, nome=None):
    nome = nome or f"capitulo-{numero:02d}/capitulo{numero:02d}"
    nb.gera_notebooks(numero, celulas, destino=f"notebooks/{nome}.ipynb")

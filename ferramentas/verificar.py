"""Confere as regras de escrita e de progressão do livro.

1. Nada prende o texto a um semestre, a uma aula ou a quem ensina.
2. Cada capítulo traz no máximo três ideias novas (campo `ideias` do cabeçalho).
3. Nenhum capítulo usa um termo que só será ensinado depois (campo `capitulo` do cabeçalho).
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
REGRAS = {
    "marcação de tempo": r"\b(encontros?|minutos?|semestre|aula passada|próxima aula|nesta aula)\b",
    "nota para quem ensina": r"\b(professora?|docente)\b",
    "nome ou versão de modelo": r"\b(GPT|Gemini|Claude|Opus|Sonnet|Haiku|Llama)\b",
}
MAXIMO_DE_IDEIAS = 3
# capítulo em que cada termo é ensinado
NASCE = {
    r"mediana": 3, r"médias?": 3,
    r"desvios? padrão": 4, r"variância": 4, r"coeficientes? de variação": 4,
    r"histogramas?": 5, r"quarti[ls]s?": 5, r"boxplots?": 5, r"assim[ée]tric[ao]s?|assimetria": 5,
    r"probabilidades?": 7, r"(curva|distribuição) normal": 7, r"escores? z": 7,
    r"estimativas?": 8, r"parâmetros?": 8, r"amostras?": 8,
    r"erros? padrão": 9, r"margem de erro": 9, r"intervalos? de confiança": 9,
    r"hipóteses? nulas?": 10,
    r"valor-p": 11, r"nível de significância": 11, r"testes? t": 11,
    r"qui-quadrado": 12, r"erros? tipo I": 12,
    r"correlaç(ão|ões)": 13, r"regress(ão|ões)": 13,
}


def cabecalho(texto):
    """Número do capítulo e lista de ideias, lidos do cabeçalho YAML."""
    bloco = re.match(r"---\n(.*?)\n---", texto, re.S)
    if not bloco:
        return None, []
    numero = re.search(r"^capitulo: *(\d+)", bloco[1], re.M)
    ideias = re.search(r"^ideias:\n((?:  - .*\n?)+)", bloco[1] + "\n", re.M)
    return (int(numero[1]) if numero else None), (re.findall(r"^  - (.*)$", ideias[1], re.M) if ideias else [])


def procurar(arquivo, texto, regras):
    for n, linha in enumerate(texto.splitlines(), 1):
        linha = re.sub(r"\]\([^)]*\)", "]", linha)  # endereço de link não é texto lido
        for motivo, padrao in regras:
            achado = re.search(rf"\b(?:{padrao})\b" if not padrao.startswith(r"\b") else padrao, linha, re.I)
            if achado:
                yield f"{arquivo.relative_to(RAIZ)}:{n}: {motivo}: {achado.group(0)!r}"


def main():
    falhas = []
    pasta = RAIZ / "capitulos"
    for arquivo in [RAIZ / "index.qmd", *sorted(pasta.glob("*.qmd"))]:
        texto = arquivo.read_text(encoding="utf-8")
        falhas += procurar(arquivo, texto, REGRAS.items())
        numero, ideias = cabecalho(texto)
        if numero is None:
            continue
        if len(ideias) > MAXIMO_DE_IDEIAS:
            falhas.append(f"{arquivo.relative_to(RAIZ)}: {len(ideias)} ideias novas; o máximo é {MAXIMO_DE_IDEIAS}")
        depois = [(f"termo do capítulo {c}", p) for p, c in NASCE.items() if c > numero]
        incluidos = [pasta / nome for nome in re.findall(r"include (\S+\.qmd)", texto)]
        for parte in [arquivo, *incluidos]:
            falhas += procurar(parte, parte.read_text(encoding="utf-8"), depois)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(falhas) or "Escrita e progressão conferidas.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())

"""Aponta, linha a linha, as marcas de redação que o material evita.

Uso:
    python ferramentas/auditar_escrita.py                 resumo por arquivo
    python ferramentas/auditar_escrita.py --linhas [arq]  cada ocorrência, com o trecho

A contagem não substitui a leitura: frase de efeito sem palavra listada passa pelo filtro.
O padrão de escrita está no README, em "Regras de escrita".

Três casos ficam fora da contagem: o ponto e vírgula entre autores nas referências (ABNT), o ponto e
vírgula do código em Python e a ementa do programa, que é texto oficial do projeto pedagógico.
"""
import ast
import html
import json
import re
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTES = ["index.qmd", "README.md", "capitulos/*.qmd", "*.docx", "_quarto*.yml",
          "notebooks/geradores/gera_capitulo*.py", "notebooks/geradores/gera_avaliacoes.py",
          "notebooks/geradores/livro.py", "notebooks/geradores/gera_template_projeto.py",
          "ferramentas/figuras*.py", "dados/FONTES.md", "TUTORIAL_MARKDOWN.md", "notebooks/people-analytics/README.md",
          "notebooks/people-analytics/*.ipynb"]
PALAVRAS = [
    "abrangente", "crucial", "dinâmic", "disruptiv", "eficaz", "essencia", "estratégic", "fundamental", "inovador",
    "poderos", "robust", "valios", "vital", "transformador", "revolucion", "impressionante", "destacar", "ressaltar",
    "enfatizar", "potencializ", "fomentar", "alavanc", "cenário", "panorama", "insight", "sinergia", "jornada",
    "mergulh", "além disso", "adicionalmente", "notavelmente", "portanto", "contudo", "frequentemente",
    "consequentemente", "sem dúvida", "na verdade", "é importante", "vale destacar", "vale lembrar", "lembre-se",
    "mudou o jogo", "o segredo", "simplesmente", "basta ", "de verdade", "mora n", "honest", "conta uma história",
]
PADROES = [
    (r"—|(?<!\d)–(?!\d)", "travessão"),
    (r";", "ponto e vírgula"),
    (r"\bnão (é|são|está|foi|era)\b[^.;:?!]{1,70}[,;:.] (é|são|está|foi|era)\b", "não é X, é Y"),
    (r"\bnão [^.]{1,60}, (e sim|mas sim)\b", "não X, e sim Y"),
    (r", e não\b", "X, e não Y"),
    (r"\bnão (apenas|só|somente)\b[^.]{1,80}\b(mas|como) também\b", "não apenas, mas também"),
    (r"\bvale mais (que|do que)\b", "vale mais que"),
    (r"\bé (justamente|exatamente|aí que|aqui que|nesse ponto que|desse ponto que)\b", "ênfase vazia"),
    (r"\b[A-Za-zà-ÿ]+, [a-zà-ÿ]+ e [a-zà-ÿ]+ etc", "etc. sem vírgula"),
]


REFERENCIA = re.compile(r"^[\s*-]*[A-ZÀ-Ý]{3,}, [^;]+; [A-ZÀ-Ý]{3,}, ")
EMENTA = "Introdução à pesquisa quantitativa: conceitos, características e tipos de pesquisa;"


def textos_do_codigo(linha):
    """Se a linha é código Python, devolve somente os textos entre aspas. Senão, a própria linha."""
    try:
        arvore = ast.parse(linha.strip())
    except SyntaxError:
        return linha
    if not re.search(r"[=(]", linha):
        return linha
    return " ".join(n.value for n in ast.walk(arvore) if isinstance(n, ast.Constant) and isinstance(n.value, str))


def limpar(t):
    if REFERENCIA.search(t) or t.startswith(EMENTA):
        t = t.replace(";", ",")
    t = re.sub(r"\$\$.*?\$\$", " ", t, flags=re.S)
    t = re.sub(r"(?<!\\)\$[^$\n]+(?<!\\)\$", " ", t)              # fórmulas
    t = re.sub(r"`[^`\n]*`", " ", t)                                # código
    t = re.sub(r"<https?:[^>]*>|https?://\S+", " ", t)
    t = re.sub(r"\]\([^)]*\)", "]", t)                              # endereço de link
    t = re.sub(r"\{[^{}\n]*\}", lambda m: " ".join(re.findall(r'(?:alt|label)="([^"]*)"', m[0])), t)
    t = re.sub(r"<[^>]+>", lambda m: " ".join(re.findall(r'(?:alt|aria-label|title|placeholder)="([^"]*)"', m[0])), t)
    t = html.unescape(t)
    # citação autor-data: o ponto e vírgula separa autores e obras
    return re.sub(r"\([^()]*[A-ZÀ-Ý]{3,}[^()]*\d{4}[^()]*\)", " ", t)


def do_qmd(texto):
    """Linhas de prosa do .qmd e frases dentro dos scripts dos simuladores."""
    texto = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"), texto, flags=re.S)
    texto = re.sub(r"::: \{\.referencias\}.*?\n:::", lambda m: "\n" * m[0].count("\n"), texto, flags=re.S)
    texto = re.sub(r"<style>.*?</style>", lambda m: "\n" * m[0].count("\n"), texto, flags=re.S)
    script, codigo = False, False
    for n, linha in enumerate(texto.splitlines(), 1):
        if "<script" in linha:
            script = True
        if script:
            crua = re.sub(r"(^|\s)//.*$", "", linha)
            for m in re.finditer(r'"([^"\n]*)"|\'([^\'\n]*)\'|`([^`\n]*)`', crua):
                frase = m[1] or m[2] or m[3] or ""
                if re.search(r"[a-zà-ÿ]{3,}.*[ à-ÿ]", frase) and not re.search(r"^[a-z-]+:|var\(--", frase):
                    yield n, limpar(re.sub(r"\$\{[^}]*\}", "0", frase))
        elif linha.startswith("```") and "{=html}" not in linha:
            codigo = not codigo if linha.strip() != "```" or codigo else codigo
        elif not codigo and not re.match(r"\s*(style=|data-|#|\.)[\w-]", linha) :
            yield n, limpar(linha)
        if "</script>" in linha:
            script = False


def do_py(texto):
    """Textos dos geradores: toda cadeia com mais de três palavras."""
    for no in ast.walk(ast.parse(texto)):
        if isinstance(no, ast.Constant) and isinstance(no.value, str) and len(no.value.split()) > 3:
            for k, linha in enumerate(no.value.split("\n")):
                if re.search(r"^\s*(import |from |#|\w+ = |\w+\(|print\(|plt\.|df|ax)|&nbsp;", linha) and "print(" not in linha:
                    if not linha.lstrip().startswith("#"):
                        continue
                yield no.lineno + k, limpar(textos_do_codigo(linha))


def do_docx(caminho):
    xml = zipfile.ZipFile(caminho).read("word/document.xml").decode("utf-8")
    for n, p in enumerate(re.findall(r"<w:p[ >].*?</w:p>", xml, re.S), 1):
        yield n, limpar(html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))))


def do_ipynb(caminho):
    """Células de texto e textos das células de código. O número é o da célula."""
    for n, celula in enumerate(json.loads(caminho.read_text(encoding="utf-8"))["cells"]):
        fonte = "".join(celula["source"])
        for _, t in do_qmd(fonte) if celula["cell_type"] == "markdown" else do_py(fonte):
            yield n, t


def linhas(caminho):
    if caminho.suffix == ".ipynb":
        return do_ipynb(caminho)
    if caminho.suffix == ".docx":
        return do_docx(caminho)
    texto = caminho.read_text(encoding="utf-8")
    return do_py(texto) if caminho.suffix == ".py" else do_qmd(texto)


def sinais(caminho):
    for n, t in linhas(caminho):
        baixo = t.lower()
        for p in PALAVRAS:
            if re.search(r"(?<![a-zà-ÿ])" + re.escape(p), baixo):
                yield n, p.strip(), t
        for padrao, nome in PADROES:
            for _ in re.finditer(padrao, t, re.I):
                yield n, nome, t


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    pedidos = [a for a in sys.argv[1:] if not a.startswith("--")]
    arquivos = [RAIZ / p for p in pedidos] or sorted({a for f in FONTES for a in RAIZ.glob(f)})
    total = 0
    for a in arquivos:
        achados = list(sinais(a))
        total += len(achados)
        if "--linhas" in sys.argv:
            for n, nome, t in achados:
                print(f"{a.relative_to(RAIZ).as_posix()}:{n}: {nome}: {t.strip()[:170]}")
        elif achados:
            conta = {}
            for _, nome, _ in achados:
                conta[nome] = conta.get(nome, 0) + 1
            print(f"{a.relative_to(RAIZ).as_posix():58} {len(achados):4}  " + ", ".join(f"{k} {v}" for k, v in sorted(conta.items(), key=lambda x: -x[1])[:6]))
    print(f"{total} sinais.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())

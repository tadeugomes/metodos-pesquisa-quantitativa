"""Confere os links internos do livro e da apresentação já gerados, e os links para os cadernos.

Uso: python ferramentas/conferir_links.py      (com docs/ já gerado)
"""
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import unquote, urlsplit

RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
COLAB = "colab.research.google.com/github/tadeugomes/metodos-pesquisa-quantitativa/blob/main/"


def main():
    paginas = {p.resolve(): p.read_text(encoding="utf-8") for p in DOCS.rglob("*.html")}
    ancoras = {p: set(re.findall(r'\bid="([^"]+)"', t)) for p, t in paginas.items()}
    falhas, total = set(), 0
    for pagina, texto in paginas.items():
        texto = re.sub(r"<script.*?</script>", "", texto, flags=re.S)
        for endereco in re.findall(r'(?:href|src|data-src|data-background-image|poster)="([^"]*)"', texto):
            endereco = unescape(endereco)
            nome = pagina.relative_to(DOCS.resolve())
            if COLAB in endereco:
                total += 1
                if not (RAIZ / unquote(endereco.split(COLAB)[1].split("#")[0])).exists():
                    falhas.add(f"{nome}: caderno não existe: {endereco}")
                continue
            partes = urlsplit(endereco)
            if partes.scheme or endereco.startswith(("//", "#/")) or not endereco:
                continue
            total += 1
            alvo = (pagina.parent / unquote(partes.path)).resolve() if partes.path else pagina
            if alvo.is_dir():
                alvo = alvo / "index.html"
            if not alvo.exists():
                falhas.add(f"{nome}: não existe: {endereco}")
            elif partes.fragment and alvo in ancoras and unquote(partes.fragment).lstrip("/") not in ancoras[alvo]:
                falhas.add(f"{nome}: âncora não existe: {endereco}")
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(sorted(falhas)) or f"{total} links conferidos em {len(paginas)} páginas.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())

"""Gera o livro e a apresentação em docs/, na ordem certa.

Uso: python renderizar.py
"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent


def main():
    subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "verificar.py")], check=True)
    subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "conferir_numeros.py")], check=True)
    # o livro vem primeiro: ele limpa docs/ antes de a apresentação entrar em docs/apresentacao
    for perfil in ("livro", "slides"):
        subprocess.run(["quarto", "render", "--profile", perfil], cwd=RAIZ, check=True)


if __name__ == "__main__":
    main()

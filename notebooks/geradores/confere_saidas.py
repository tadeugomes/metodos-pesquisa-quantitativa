# -*- coding: utf-8 -*-
"""Mostra as saidas salvas dos notebooks do livro que indicam problema. Uso: confere_saidas.py [-v] arquivo ..."""
import sys

import nbformat

sys.stdout.reconfigure(encoding="utf-8")

falhas = 0
for caminho in [a for a in sys.argv[1:] if a != "-v"]:
    nb = nbformat.read(caminho, 4)
    textos = [s.get("text", "") for c in nb.cells if c.cell_type == "code" for s in c.outputs]
    erros = [s for c in nb.cells if c.cell_type == "code" for s in c.outputs if s.output_type == "error" or s.get("name") == "stderr"]
    vazias = sum(1 for c in nb.cells if c.cell_type == "code" and c.execution_count is None)
    ruins = [l for t in textos for l in t.splitlines() if "[X" in l]
    falhas += bool(erros or ruins or vazias)
    print(f"{caminho}: {sum(t.count('[ok]') for t in textos)} [ok], {len(ruins)} [X], {len(erros)} avisos ou erros, {vazias} celulas sem executar")
    for l in ruins + [str(e.get("text", e.get("evalue")))[:300] for e in erros]:
        print("   ", l)
    if "-v" in sys.argv:
        print("\n".join(textos))
sys.exit(1 if falhas else 0)

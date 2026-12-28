"""Recalcula, a partir dos dados, os números escritos nos capítulos e nas atividades.

Cada item traz o trecho como está no texto, com {} no lugar do número, e o valor calculado.
Uso: python ferramentas/conferir_numeros.py
"""
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
TURMAS = {"A": [0, 2, 4, 5, 5, 6, 8, 10], "B": [4, 4.5, 5, 5, 5, 5, 5.5, 6]}
B_COM_EXTREMOS = [0, 4.5, 5, 5, 5, 5, 5.5, 10]


def br(valor, casas):
    return f"{valor:.{casas}f}".replace(".", ",")


def dp(valores):
    return pd.Series(valores, dtype=float).std(ddof=0)


def cv(valores):
    return 100 * dp(valores) / pd.Series(valores, dtype=float).mean()


def itens():
    lojas = pd.read_csv(RAIZ / "dados" / "rede_12_lojas.csv")
    postos = pd.read_csv(RAIZ / "dados" / "postos_gasolina_ma_2025.csv")
    anp = pd.read_csv(RAIZ / "dados" / "anp_precos_revenda_ma_2025.csv")
    por_posto = anp.groupby(["produto", "cnpj_da_revenda"])["valor_venda"].mean()
    gasolina, etanol = por_posto["GASOLINA"], por_posto["ETANOL"]
    fat, fun = lojas["faturamento_mil"], lojas["funcionarios"]
    capital, interior = (fat[lojas["regiao"] == r] for r in ("Capital", "Interior"))
    slz, itz = (postos.loc[postos["municipio"] == m, "preco_medio"] for m in ("SAO LUIS", "IMPERATRIZ"))
    a, b = pd.Series(TURMAS["A"], dtype=float), pd.Series(TURMAS["B"], dtype=float)
    perto = lambda s: int(((s - 100).abs() <= 10).sum())

    assert a.mean() == b.mean() == 5 and capital.mean() == interior.mean() == 100 and fun.mean() == 10
    assert sum(B_COM_EXTREMOS) / 8 == 5
    return {
        "dispersao.qmd": [
            ("[{}]{{.numerao}}\n\npontos: notas espalhadas", br(dp(a), 2)),
            ("[{}]{{.numerao}}\n\nponto: notas parecidas", br(dp(b), 2)),
            ("= 70 |", ((a - 5) ** 2).sum() == 70),
            ("70 ÷ 8 = {} |", br(a.var(ddof=0), 2)),
            ("18 ÷ 8 = **{}**", br((a - 5).abs().mean(), 2)),
            ("[{}]{{.numerao}}\n\nos dados são uma parte do grupo", br(a.std(), 2)),
            ("desvio de R\\$ {} mil. Na capital", br(dp(interior), 1)),
            ("com desvio de R\\$ {} mil", br(dp(capital), 1)),
            ("[{}]{{.numerao}}\n\nmil reais de desvio", br(dp(fat), 1)),
            ("[{}]{{.numerao}}\n\npessoas de desvio", br(dp(fun), 1)),
            ("÷ 100 = **{}%**", br(cv(fat), 1)),
            ("÷ 10 = **{}%**", br(cv(fun), 1)),
            ("{} postos em São Luís", len(slz)),
            ("e {} em Imperatriz", len(itz)),
            ("**{}%** em São Luís", br(cv(slz), 1)),
            ("**{}%** em Imperatriz", br(cv(itz), 1)),
            ("variam mais que o dobro, em proporção", 2 < cv(itz) / cv(slz) < 3),
            ("em Imperatriz foi de R\\$ {}", f"{br(itz.mean(), 2)}, com desvio padrão de R\\$ {br(dp(itz), 2)} (ANP"),
        ],
        "atividade-04.qmd": [
            ("média continua em **5,00**, e o desvio padrão passa de **0,56** para **{}**", br(dp(B_COM_EXTREMOS), 2)),
            ("Na capital, **{} de 6**", perto(capital)),
            ("No interior, **{} de 6**", perto(interior)),
            ("| Gasolina | {} |", f"{len(gasolina)} | R\\$ {br(gasolina.mean(), 2)} | R\\$ {br(dp(gasolina), 2)} | {br(cv(gasolina), 1)}%"),
            ("| Etanol | {} |", f"{len(etanol)} | R\\$ {br(etanol.mean(), 2)} | R\\$ {br(dp(etanol), 2)} | {br(cv(etanol), 1)}%"),
        ],
    }


def ptb(valor, casas=0):
    """1.234,5"""
    return f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def itens_dos_outros():
    """Os demais capítulos: porcentagens do IBGE, preços da ANP, balanços da CVM e testes."""
    from math import comb, ceil
    from itertools import combinations
    import statsmodels.api as sm
    from scipy import stats
    D = RAIZ / "dados"
    lojas, postos, cvm, par = (pd.read_csv(D / f) for f in ("rede_12_lojas.csv", "postos_gasolina_ma_2025.csv", "cvm_receita_2024.csv", "gasolina_etanol_148_postos.csv"))

    def cempre(recorte):
        d = pd.read_csv(D / f"cempre_{recorte}.csv").iloc[1:]
        v = pd.Series(pd.to_numeric(d["V"], errors="coerce").values, index=d["D4N"].values)
        return v[[i for i in v.index if i.startswith("G ")][0]], v["Total"]
    (g_ma, t_ma), (g_br, t_br) = cempre("maranhao"), cempre("brasil")
    nasc = pd.read_csv(D / "demografia_nascimentos_por_faixa.csv")["nascimentos"]
    rec, luc, p = cvm["receita_bi"], cvm["lucro_bi"], postos["preco_medio"]
    maior = rec.idxmax()
    ilha = postos["municipio"].isin(["SAO LUIS", "SAO JOSE DE RIBAMAR"])
    slz, itz = (postos[postos["municipio"] == m] for m in ("SAO LUIS", "IMPERATRIZ"))
    preco = lambda q, b: q.loc[q["bandeira"] == b, "preco_medio"]
    welch = lambda a, b: stats.ttest_ind(a, b, equal_var=False)
    q1, q2, q3 = rec.quantile([.25, .5, .75])
    z = lambda c: (5.95 - c["preco_medio"].mean()) / dp(c["preco_medio"])
    x30 = pd.read_csv(D / "amostra_30_postos.csv")["preco_medio"]
    n = lambda m: ceil((1.96 / m) ** 2 * .25 - 1e-9)

    nova, antiga = [8, 12, 9, 15, 11, 11], [5, 7, 3, 9, 6, 6]
    todas = nova + antiga
    somas = [2 * sum(c) / 6 - sum(todas) / 6 for c in combinations(todas, 6)]
    parte = lambda d: sum(abs(s) >= d - 1e-9 for s in somas)
    tv = welch(nova, antiga)
    qui = lambda *l: stats.chi2_contingency([list(a) for a in l], correction=False)
    grande = rec > q2
    lucro = luc > 0
    porte = qui((sum(lucro & ~grande), sum(~lucro & ~grande)), (sum(lucro & grande), sum(~lucro & grande)))
    r, re = stats.linregress(lojas["anuncios_mil"], lojas["faturamento_mil"]), stats.linregress(par["gasolina"], par["etanol"])
    sse = ((lojas["faturamento_mil"] - 25 - 12.5 * lojas["anuncios_mil"]) ** 2).sum()
    ti = welch(p[~ilha], p[ilha])
    dez = [c["preco_medio"] for _, c in postos.groupby("municipio") if len(c) >= 8]
    dif = par["gasolina"] - par["etanol"]
    rede, interior = (postos["bandeira"] == "de rede") * 1.0, (~ilha) * 1.0
    multi = sm.OLS(p, sm.add_constant(pd.DataFrame({"rede": rede, "interior": interior}))).fit()
    m = lambda b, onde: br(p[(postos["bandeira"] == b) & onde].mean(), 2)
    um = stats.ttest_1samp(x30, 6.1)
    finita = lambda N: ceil(384.16 / (1 + 383.16 / N))
    p50 = lambda k, d=10: 2 * stats.t.sf(.5 / (d * (2 / k) ** .5), 2 * k - 2)
    return {
        "porcentagem.qmd": [("O IBGE registrou {} empresas de comércio", ptb(g_ma)), ("cadastradas no Maranhão ({}%)", br(100 * g_ma / t_ma, 1)), ("das {} empresas cadastradas", ptb(t_ma))],
        "variaveis.qmd": [("nasceram {} empresas com empregados", ptb(nasc.sum())), ("{}% das empresas nasceram com até 49", br(100 * nasc[0] / nasc.sum() + 6.3, 1)),
                          ("41,4 − {} = **14 pontos", br(100 * g_br / t_br, 1)), ("participação **{}% maior**", round(100 * (41.4 / 27.4 - 1)))],
        "centro.qmd": [("[{}]{{.numerao}}", br(rec.mean(), 1)), ("[{}]{{.numerao}}", br(q2, 1)), ("das companhias, ou {} de 449", int((rec > rec.mean()).sum())),
                       ("teve receita de R\\$ {} bilhões", round(rec[maior])), ("média ponderada é **{}**", br((90 + 6930) / 1000, 2))],
        "fontes.qmd": [("Das 451 companhias, {} publicam", int((pd.read_csv(D / "cvm_dre_2024.csv")["ESCALA_MOEDA"] == "MIL").sum()))],
        "forma.qmd": [("nos {} postos pesquisados", len(p)), ("foi de R\\$ {}, com", br(p.mean(), 2)), ("desvio padrão de R\\$ {}", br(dp(p), 2)), ("R\\$ {} para as rotas da Ilha", br(p[ilha].mean(), 2)),
                      ("R\\$ {} para as do continente", br(p[~ilha].mean(), 2)), ("**{}** companhias aparecem como pontos isolados", int((rec > q3 + 1.5 * (q3 - q1)).sum())), ("acima de {} bilhões", br(q3 + 1.5 * (q3 - q1), 1))],
        "acaso.qmd": [("| **+{}** |", br(z(slz), 1)), ("| **−{}** |", br(-z(itz), 1)), ("uma vez em cada **{}**", round(1 / stats.norm.cdf(-3), -1).__int__()), ("O desvio padrão (R\\$ {} bi)", round(dp(rec)))],
        "amostra.qmd": [("é de R\\$ {}.", br(x30.mean(), 2)), ("São Luís tem {}% dos postos", round(100 * len(slz) / len(p)))],
        "margem.qmd": [("média de R\\$ {} e desvio", br(x30.mean(), 2)), ("0,37 ÷ 5,48 = **{}**", br(x30.std() / 30 ** .5, 2)), ("passa de {} para", n(.1)), ("para **{}**, quase", n(.05))],
        "hipotese.qmd": [("**Nova** | 8, 12, 9, 15, 11, 11 | **{}** |", int(sum(nova) / 6)), ("[R\\$ {}]{{.numerao}}", br(preco(slz, "de rede").mean(), 2)), ("[R\\$ {}]{{.numerao}}", br(preco(slz, "branca").mean(), 2)), ("menos de 1 a cada 100**", parte(5) / len(somas) < .01)],
        "comparar.qmd": [("em qualquer direção | {} |", parte(5)), ("grupos de 6 | {} |", comb(12, 6)), ("*p* = {}% e não se rejeita", round(100 * parte(3) / 924)), ("Com **4**, *p* = {}%", br(100 * parte(4) / 924, 1)),
                         ("5 ÷ 1,29 = **{}**", br(tv.statistic, 1)), ("No exemplo, *p* = **{}**", br(tv.pvalue, 3)), ("5 centavos | 2,3 | **{}** |", br(welch(preco(slz, "de rede"), preco(slz, "branca")).pvalue, 2)),
                         ("1 centavo | 0,2 | **{}** |", br(welch(preco(postos, "de rede"), preco(postos, "branca")).pvalue, 2)), ("| 100 | 0,4 | {} |", br(p50(100), 2)), ("| 1.000 | 1,1 | {} |", br(p50(1000), 2)), ("| 3,5 | **< 0,001** |", p50(10_000) < .001)],
        "categorias.qmd": [("custa **R\\$ {}** a mais que o etanol", br(dif.mean(), 2)), ("Dez cidades: {} postos", sum(map(len, dez))),
                           ("χ² = 8 e *p* = **{}**", br(qui((60, 40), (40, 60)).pvalue, 3)), ("(*p* = {})", br(qui((57, 43), (43, 57)).pvalue, 3)), ("(*p* = {})", br(qui((56, 44), (44, 56)).pvalue, 2)), ("| 0,8 | **{}** |", br(qui((6, 4), (4, 6)).pvalue, 2)),
                           ("χ² = {} e *p* < 0,001", br(porte.statistic, 1)), ("| **Menores** (225) | {} |", int(sum(lucro & ~grande))), ("| **Maiores** (224) | {} |", int(sum(lucro & grande)))],
        "relacao.qmd": [("No interior, o preço é **{}** centavos", round(100 * multi.params["interior"])), ("receita e lucro, resulta em {} |", br(rec.corr(luc, method="spearman"), 2)),
                        ("*r* = **{}**", br(r.rvalue, 2)), ("= 25 + 12{,}5 \\times", abs(r.slope - 12.5) < 1e-9 and abs(r.intercept - 25) < 1e-9), ("[{}]{{.numerao}}", ptb(sse)), ("[{}%]{{.numerao}}", round(100 * r.rvalue ** 2)),
                        ("**etanol = {} × gasolina**", f"{br(re.intercept, 2)} + {br(re.slope, 2)}"), ("R² = {} e *p* < 0,001", br(re.rvalue ** 2, 2)), ("Nenhum dos 148 postos", (par["etanol"] > .7 * par["gasolina"]).all()),
                        ("*r* = {} e, sem a Petrobras", br(rec.corr(luc), 2)), ("sem a Petrobras, {} |", br(rec.drop(maior).corr(luc.drop(maior)), 2)), ("(*r* = {})", br(lojas["funcionarios"].corr(lojas["faturamento_mil"]), 3))],
        "comunicar.qmd": [("(t = {}, gl = 129 e p < 0,001)", br(ti.statistic, 2)), ("R\\$ {} maior no interior", br(p[~ilha].mean() - p[ilha].mean(), 2))],
        "varias-explicacoes.qmd": [("| **Na Ilha** | {} | **5", f"R\\$ {m('branca', ilha)} | R\\$ {m('de rede', ilha)}"), ("| **No interior** | {} | **5", f"R\\$ {m('branca', ~ilha)} | R\\$ {m('de rede', ~ilha)}"),
                                   ("porque {}% dos postos de rede", round(100 * ilha[rede == 1].mean())), ("e {}% dos de bandeira", round(100 * ilha[rede == 0].mean())),
                                   ("Rede** | + 5 centavos | {} |", br(multi.pvalues["rede"], 2)), ("Interior** | + {} centavos", round(100 * multi.params["interior"])), ("R² = {}**", br(multi.rsquared, 2)),
                                   ("5{,}68 + 0{,}05", [round(multi.params[k], 2) for k in ("const", "rede")] == [5.68, .05])],
        "_varias-lugar.qmd": [("BASE = {}, REDE", f"{multi.params['const']:.4f}"), ("REDE = {}, INTERIOR", f"{multi.params['rede']:.4f}"[1:]), ("INTERIOR = {}, BRANCA", f"{multi.params['interior']:.4f}"[1:])],
        "medir-bem.qmd": [("| **{}** | **278**", finita(236)), ("| **147** | **{}** |", finita(1000)), ("**278** | **{}** |", finita(10_000)), ("**370** | **{}** |", finita(100_000))],
        "prever-saida.qmd": [("**Companhias** | {} |", " | ".join(str(int(((rec >= a) & (rec < 10 * a)).sum() if a > .001 else (rec < .01).sum())) for a in (.001, .01, .1, 1, 10, 100))), ("escala comum, {}% das", round(100 * (rec < 50).mean()))],
        "escolher-teste.qmd": [("*t* = **−{}**", br(-um.statistic, 1)), ("*p* = **{}**. Se", br(um.pvalue, 2)), ("cerca de {} centavos", round(100 * (6.1 - x30.mean()))), ("*F* = **{}**", br(stats.f_oneway(*dez).statistic, 1)), ("reúne {} postos das dez", sum(map(len, dez))), ("**R\\$ {} a mais**", br(dif.mean(), 2)), ("das diferenças é de R\\$ {}", br(dif.std(), 2)), ("Spearman é **{}**", br(rec.corr(luc, method="spearman"), 2))],
    }


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    falhas, total = [], 0
    for nome, lista in {**itens(), **itens_dos_outros()}.items():
        texto = (RAIZ / "capitulos" / nome).read_text(encoding="utf-8")
        for trecho, valor in lista:
            total += 1
            if type(valor).__name__ in ("bool", "bool_"):
                certo, esperado = bool(valor) and trecho in texto, trecho
            else:
                esperado = trecho.format(valor)
                certo = esperado in texto
            if not certo:
                falhas.append(f"{nome}: o texto deveria trazer {esperado!r}")
    print("\n".join(falhas) or f"{total} números conferidos com os dados.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())

"""Gera as bases que o livro usa além dos arquivos oficiais.

rede_12_lojas.csv           rede fictícia: a base pequena, que cabe inteira na tela
postos_gasolina_ma_2025.csv preço médio de 2025 em cada posto do Maranhão (uma linha por posto), a partir da ANP
amostra_30_postos.csv       30 desses postos, sorteados com semente fixa
cvm_receita_2024.csv        receita e lucro das companhias abertas, em bilhões de reais, a partir da CVM

Uso: python dados/gerar_bases_do_livro.py
"""
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).resolve().parent

# anúncios do mês, em mil reais: a reta de mínimos quadrados é faturamento = 25 + 12,5 x anúncios
ANUNCIOS = [2, 5, 4, 7, 8, 10, 6, 4, 5, 7, 7, 7]
# mesma média de faturamento nas duas regiões; o que muda é o quanto as lojas se afastam dela
LOJAS = [
    ("L01", "Capital", "pequena", 4, 40), ("L02", "Capital", "pequena", 7, 70),
    ("L03", "Capital", "média", 9, 90), ("L04", "Capital", "média", 11, 110),
    ("L05", "Capital", "grande", 13, 130), ("L06", "Capital", "grande", 16, 160),
    ("L07", "Interior", "média", 9, 90), ("L08", "Interior", "média", 9, 95),
    ("L09", "Interior", "média", 10, 100), ("L10", "Interior", "média", 10, 100),
    ("L11", "Interior", "média", 11, 105), ("L12", "Interior", "média", 11, 110),
]


def main():
    lojas = pd.DataFrame(LOJAS, columns=["loja", "regiao", "porte", "funcionarios", "faturamento_mil"])
    lojas["anuncios_mil"] = ANUNCIOS
    lojas.to_csv(PASTA / "rede_12_lojas.csv", index=False, lineterminator="\n")

    anp = pd.read_csv(PASTA / "anp_precos_revenda_ma_2025.csv")
    gasolina = anp[anp["produto"] == "GASOLINA"]
    postos = (gasolina.groupby(["municipio", "cnpj_da_revenda"])["valor_venda"].agg(["mean", "size"])
              .reset_index().rename(columns={"mean": "preco_medio", "size": "coletas"}))
    postos.insert(0, "posto", [f"P{i:03d}" for i in range(1, len(postos) + 1)])
    postos["preco_medio"] = postos["preco_medio"].round(4)
    # nove postos trocaram de bandeira no ano: vale a que aparece em mais coletas
    bandeira = gasolina.groupby("cnpj_da_revenda")["bandeira"].agg(lambda b: b.mode().iloc[0])
    postos["bandeira"] = postos["cnpj_da_revenda"].map(bandeira).eq("BRANCA").map({True: "branca", False: "de rede"})
    postos = postos.drop(columns="cnpj_da_revenda")
    postos.to_csv(PASTA / "postos_gasolina_ma_2025.csv", index=False, lineterminator="\n")
    # a semente fixa o sorteio: qualquer pessoa chega aos mesmos 30 postos
    postos.sample(30, random_state=161).sort_index().to_csv(PASTA / "amostra_30_postos.csv", index=False, lineterminator="\n")

    # postos que vendem os dois combustíveis: preço médio de cada um no ano
    dois = (anp[anp["produto"].isin(["GASOLINA", "ETANOL"])].groupby(["municipio", "cnpj_da_revenda", "produto"])["valor_venda"]
            .mean().unstack().dropna().round(4).reset_index().rename(columns={"GASOLINA": "gasolina", "ETANOL": "etanol"}))
    dois[["municipio", "gasolina", "etanol"]].to_csv(PASTA / "gasolina_etanol_148_postos.csv", index=False, lineterminator="\n")

    # sete companhias declaram em reais e as demais, em milhares; duas têm receita negativa e ficam fora
    cvm = pd.read_csv(PASTA / "cvm_dre_2024.csv")
    divisor = cvm["ESCALA_MOEDA"].map({"MIL": 1e6, "UNIDADE": 1e9})
    cvm = pd.DataFrame({"companhia": cvm["DENOM_CIA"], "setor": cvm["setor"].fillna("não informado"),
                        "receita_bi": (cvm["receita"] / divisor).round(6), "lucro_bi": (cvm["lucro_liquido"] / divisor).round(6)})
    cvm = cvm[cvm["receita_bi"] > 0]
    cvm.to_csv(PASTA / "cvm_receita_2024.csv", index=False, lineterminator="\n")
    print(len(lojas), "lojas |", len(postos), "postos |", len(cvm), "companhias")


if __name__ == "__main__":
    main()

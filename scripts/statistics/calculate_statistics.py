import sys
from pathlib import Path

import pandas as pd


# ============================================================
# Diretórios do projeto
# ============================================================

diretorio_atual = Path(__file__).resolve().parent

# O arquivo está em scripts/statistics/, por isso são necessários
# dois níveis acima de scripts/ para chegar à raiz do projeto.
diretorio_projeto = (
    diretorio_atual
    .parent
    .parent
)


# A pasta da rodada é informada pelo play.sh.
if len(sys.argv) != 3:

    raise RuntimeError(
        "Informe a implementação e o diretório da rodada."
    )


diretorio_rodada = Path(
    sys.argv[2]
).resolve()


diretorio_benchmarks = (
    diretorio_rodada /
    "results" /
    "benchmarks"
)


diretorio_summaries = (
    diretorio_rodada /
    "results" /
    "summaries"
)


# ============================================================
# Implementação analisada
# ============================================================

implementacao = sys.argv[1].lower()


rotulos = {
    "python": "Python",
    "cpp": "Cpp",
    "pycpp": "PyCpp"
}


if implementacao not in rotulos:

    raise RuntimeError(
        "Implementação inválida. "
        "Use: python, cpp ou pycpp."
    )


rotulo = rotulos[
    implementacao
]


# ============================================================
# Arquivos
# ============================================================

arquivo_entrada = (
    diretorio_benchmarks /
    f"benchmark_results_{implementacao}.csv"
)

arquivo_saida = (
    diretorio_summaries /
    f"summary_{implementacao}.csv"
)


# ============================================================
# Leitura dos resultados
# ============================================================

dados = pd.read_csv(
    arquivo_entrada
)


# ============================================================
# Cálculo das estatísticas
# ============================================================

resumo = (
    dados
    .groupby([
        "algoritmo",
        "entrada",
        "n"
    ])
    ["tempo_ms"]
    .agg([
        "mean",
        "std"
    ])
    .reset_index()
)


resumo = resumo.rename(
    columns={
        "mean": "media_ms",
        "std": "desvio_padrao_ms"
    }
)


# ============================================================
# Exibição dos resultados
# ============================================================

print(
    resumo
)


# ============================================================
# Gravação do resumo
# ============================================================

diretorio_summaries.mkdir(
    parents=True,
    exist_ok=True
)


resumo.to_csv(
    arquivo_saida,
    index=False
)


print()

print(
    f"Análise do {rotulo} concluída."
)

# Exibe o caminho a partir da pasta raiz do projeto.
caminho_exibicao = (
    Path(diretorio_projeto.name) /
    arquivo_saida.relative_to(
        diretorio_projeto
    )
)

print(
    "Resumo salvo em:",
    caminho_exibicao
)

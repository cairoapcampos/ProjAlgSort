import pandas as pd
from pathlib import Path


# ============================================================
# Diretórios do projeto
# ============================================================

diretorio_atual = Path(__file__).resolve().parent
diretorio_projeto = diretorio_atual.parent.parent

diretorio_benchmarks = (
    diretorio_projeto /
    "results" /
    "benchmarks"
)

diretorio_summaries = (
    diretorio_projeto /
    "results" /
    "summaries"
)


# ============================================================
# Arquivos
# ============================================================

arquivo_entrada = (
    diretorio_benchmarks /
    "benchmark_results_python.csv"
)

arquivo_saida = (
    diretorio_summaries /
    "summary_python.csv"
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

print(resumo)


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
print("Análise do Python concluída.")
print(
    "Resumo salvo em:",
    arquivo_saida
)

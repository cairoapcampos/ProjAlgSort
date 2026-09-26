import warnings

warnings.filterwarnings(
    "ignore",
    message="Unable to import Axes3D.*"
)

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# ============================================================
# Diretórios do projeto
# ============================================================

diretorio_atual = Path(__file__).resolve().parent
diretorio_projeto = diretorio_atual.parent.parent

diretorio_summaries = (
    diretorio_projeto /
    "results" /
    "summaries"
)

diretorio_tabelas = (
    diretorio_projeto /
    "tables" /
    "comparison"
)


# ============================================================
# Arquivos
# ============================================================

arquivo_python = (
    diretorio_summaries /
    "summary_python.csv"
)

arquivo_cpp = (
    diretorio_summaries /
    "summary_cpp.csv"
)

arquivo_pycpp = (
    diretorio_summaries /
    "summary_pycpp.csv"
)


# ============================================================
# Leitura dos resultados
# ============================================================

dados_python = pd.read_csv(
    arquivo_python
)

dados_cpp = pd.read_csv(
    arquivo_cpp
)

dados_pycpp = pd.read_csv(
    arquivo_pycpp
)


# Cria a pasta de tabelas comparativas caso ela não exista.
diretorio_tabelas.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# Funções auxiliares
# ============================================================

def obter_resultados(
    dados,
    tipo_entrada,
    nome_algoritmo
):

    dados_filtrados = dados[
        (dados["entrada"] == tipo_entrada) &
        (dados["algoritmo"] == nome_algoritmo)
    ].copy()


    dados_filtrados = dados_filtrados.sort_values(
        by="n"
    )


    return dados_filtrados


def formatar_nome_entrada(
    tipo_entrada
):

    if tipo_entrada == "crescente":
        return "Crescente"

    if tipo_entrada == "decrescente":
        return "Decrescente"

    if tipo_entrada == "aleatoria":
        return "Aleatória"

    return tipo_entrada


def formatar_nome_algoritmo(
    nome_algoritmo
):

    return (
        nome_algoritmo
        .lower()
        .replace(" ", "_")
    )


# ============================================================
# Geração das tabelas comparativas
# ============================================================

def gerar_tabela(
    nome_algoritmo,
    tipo_entrada
):

    resultados_python = obter_resultados(
        dados_python,
        tipo_entrada,
        nome_algoritmo
    )


    resultados_cpp = obter_resultados(
        dados_cpp,
        tipo_entrada,
        nome_algoritmo
    )


    resultados_pycpp = obter_resultados(
        dados_pycpp,
        tipo_entrada,
        nome_algoritmo
    )


    tamanhos = resultados_python[
        "n"
    ].tolist()


    if (
        tamanhos != resultados_cpp["n"].tolist() or
        tamanhos != resultados_pycpp["n"].tolist()
    ):

        raise RuntimeError(
            "Os tamanhos das entradas não são iguais "
            "entre Python, Cpp e PyCpp."
        )


    linhas = []


    for i in range(len(tamanhos)):

        linhas.append([
            f"{tamanhos[i]}",

            f"{resultados_python.iloc[i]['media_ms']:.6f}",
            f"{resultados_python.iloc[i]['desvio_padrao_ms']:.6f}",

            f"{resultados_cpp.iloc[i]['media_ms']:.6f}",
            f"{resultados_cpp.iloc[i]['desvio_padrao_ms']:.6f}",

            f"{resultados_pycpp.iloc[i]['media_ms']:.6f}",
            f"{resultados_pycpp.iloc[i]['desvio_padrao_ms']:.6f}"
        ])


    colunas = [
        "Tamanho da\nEntrada (n)",

        "Tempo Médio de\nExecução (ms)",
        "Desvio Padrão\n(ms)",

        "Tempo Médio de\nExecução (ms)",
        "Desvio Padrão\n(ms)",

        "Tempo Médio de\nExecução (ms)",
        "Desvio Padrão\n(ms)"
    ]


    figura, eixo = plt.subplots(
        figsize=(18, 5)
    )


    eixo.axis(
        "off"
    )


    tabela = eixo.table(
        cellText=linhas,
        colLabels=colunas,
        cellLoc="center",
        colLoc="center",
        loc="center",
        bbox=[0.0, 0.08, 1.0, 0.70]
    )


    tabela.auto_set_font_size(
        False
    )

    tabela.set_fontsize(
        10
    )


    larguras = [
        0.16,
        0.14,
        0.14,
        0.14,
        0.14,
        0.14,
        0.14
    ]


    quantidade_linhas = len(linhas)


    for coluna, largura in enumerate(larguras):

        tabela[(0, coluna)].set_width(
            largura
        )


        for linha in range(
            1,
            quantidade_linhas + 1
        ):

            tabela[(linha, coluna)].set_width(
                largura
            )


    # ========================================================
    # Bordas da tabela
    # ========================================================

    for (linha, coluna), celula in tabela.get_celld().items():

        celula.set_edgecolor(
            "black"
        )


        celula.visible_edges = ""


        celula.get_text().set_ha(
            "center"
        )


        celula.get_text().set_va(
            "center"
        )


        if linha == 0:

            celula.visible_edges = "B"

            celula.set_linewidth(
                1.0
            )


        if linha == quantidade_linhas:

            celula.visible_edges = "B"

            celula.set_linewidth(
                1.5
            )


    # ========================================================
    # Cabeçalhos superiores das implementações
    # ========================================================

    eixo.text(
        0.30,
        0.86,
        "Python",
        ha="center",
        va="center",
        transform=eixo.transAxes
    )


    eixo.text(
        0.58,
        0.86,
        "Cpp",
        ha="center",
        va="center",
        transform=eixo.transAxes
    )


    eixo.text(
        0.86,
        0.86,
        "PyCpp",
        ha="center",
        va="center",
        transform=eixo.transAxes
    )


    eixo.plot(
        [0.0, 1.0],
        [0.91, 0.91],
        transform=eixo.transAxes,
        linewidth=1.5,
        color="black"
    )


    eixo.plot(
        [0.0, 1.0],
        [0.81, 0.81],
        transform=eixo.transAxes,
        linewidth=1.0,
        color="black"
    )


    # ========================================================
    # Título
    # ========================================================

    nome_entrada = formatar_nome_entrada(
        tipo_entrada
    )


    eixo.set_title(
        f"{nome_algoritmo} — "
        f"Comparação Python × Cpp × PyCpp — "
        f"Entrada {nome_entrada}",
        pad=35
    )


    plt.tight_layout()


    nome_algoritmo_arquivo = formatar_nome_algoritmo(
        nome_algoritmo
    )


    caminho = (
        diretorio_tabelas /
        (
            "comparison_table_"
            f"{nome_algoritmo_arquivo}_"
            f"{tipo_entrada}.png"
        )
    )


    plt.savefig(
        caminho,
        dpi=300,
        bbox_inches="tight"
    )


    plt.close(
        figura
    )


# ============================================================
# Programa principal
# ============================================================

def main():

    algoritmos = [
        "Radix Sort",
        "Heap Sort",
        "Shell Sort"
    ]


    tipos_entrada = [
        "decrescente",
        "crescente",
        "aleatoria"
    ]


    for nome_algoritmo in algoritmos:

        for tipo_entrada in tipos_entrada:

            gerar_tabela(
                nome_algoritmo,
                tipo_entrada
            )


    print(
        "Tabelas comparativas entre Python, Cpp e PyCpp "
        "geradas com sucesso."
    )


    print(
        "Arquivos salvos em:",
        diretorio_tabelas
    )


if __name__ == "__main__":
    main()

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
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

diretorio_graficos = (
    diretorio_projeto /
    "graphs" /
    "python"
)


# ============================================================
# Arquivos
# ============================================================

arquivo_resumo = (
    diretorio_summaries /
    "summary_python.csv"
)


# ============================================================
# Leitura dos resultados
# ============================================================

dados = pd.read_csv(
    arquivo_resumo
)


# Tamanhos utilizados no experimento.
tamanhos = sorted(
    dados["n"].unique().tolist()
)


# Valores usados no eixo x.
posicoes = list(
    range(len(tamanhos))
)


# Cria a pasta de gráficos caso ela ainda não exista.
diretorio_graficos.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# Funções auxiliares
# ============================================================

def obter_resultados(tipo_entrada, nome_algoritmo):

    dados_algoritmo = dados[
        (dados["entrada"] == tipo_entrada) &
        (dados["algoritmo"] == nome_algoritmo)
    ].copy()

    dados_algoritmo = dados_algoritmo.sort_values(
        by="n"
    )

    medias = dados_algoritmo[
        "media_ms"
    ].tolist()

    desvios = dados_algoritmo[
        "desvio_padrao_ms"
    ].tolist()

    return medias, desvios


def configurar_grafico_linhas(
    eixo,
    escala_logaritmica=False
):

    # Mostra os tamanhos das entradas no eixo x.
    eixo.set_xticks(
        posicoes
    )

    eixo.set_xticklabels(
        tamanhos
    )

    eixo.set_xlabel(
        "Tamanho da Entrada (n)"
    )

    eixo.set_ylabel(
        "Tempo Médio de Execução (ms)"
    )


    # Define a escala do eixo y.
    if escala_logaritmica:

        eixo.set_yscale(
            "log"
        )

    else:

        # Aumenta a quantidade de divisões no eixo y.
        eixo.yaxis.set_major_locator(
            MaxNLocator(nbins=10)
        )


    # Grade quadriculada com linhas tracejadas.
    eixo.grid(
        True,
        which="both",
        axis="both",
        linestyle="--",
        alpha=0.4
    )


    eixo.legend()


def configurar_grafico_barras(
    eixo,
    escala_logaritmica=False
):

    # Mostra os tamanhos das entradas no eixo x.
    eixo.set_xticks(
        posicoes
    )

    eixo.set_xticklabels(
        tamanhos
    )

    eixo.set_xlabel(
        "Tamanho da Entrada (n)"
    )

    eixo.set_ylabel(
        "Tempo Médio de Execução (ms)"
    )


    # Define a escala do eixo y.
    if escala_logaritmica:

        eixo.set_yscale(
            "log"
        )

    else:

        # Aumenta a quantidade de divisões no eixo y.
        eixo.yaxis.set_major_locator(
            MaxNLocator(nbins=10)
        )


    # Mantém a grade horizontal nos gráficos de barras.
    eixo.grid(
        axis="y"
    )


    eixo.legend()


# ============================================================
# Geração dos quatro gráficos de cada tipo de entrada
# ============================================================

def gerar_graficos(
    tipo_entrada,
    titulo_geral,
    nome_arquivo
):

    medias_radix, desvios_radix = obter_resultados(
        tipo_entrada,
        "Radix Sort"
    )

    medias_heap, desvios_heap = obter_resultados(
        tipo_entrada,
        "Heap Sort"
    )

    medias_shell, desvios_shell = obter_resultados(
        tipo_entrada,
        "Shell Sort"
    )


    # Cria uma figura com quatro gráficos.
    figura, eixos = plt.subplots(
        2,
        2,
        figsize=(18, 10)
    )


    # ========================================================
    # Gráfico 1 - Linhas em escala normal
    # ========================================================

    eixos[0][0].plot(
        posicoes,
        medias_radix,
        marker="o",
        label="Radix Sort"
    )

    eixos[0][0].plot(
        posicoes,
        medias_heap,
        marker="s",
        label="Heap Sort"
    )

    eixos[0][0].plot(
        posicoes,
        medias_shell,
        marker="^",
        label="Shell Sort"
    )

    eixos[0][0].set_title(
        "Gráfico de Linhas — Escala Normal"
    )

    configurar_grafico_linhas(
        eixos[0][0],
        escala_logaritmica=False
    )


    # ========================================================
    # Gráfico 2 - Linhas em escala logarítmica
    # ========================================================

    eixos[0][1].plot(
        posicoes,
        medias_radix,
        marker="o",
        label="Radix Sort"
    )

    eixos[0][1].plot(
        posicoes,
        medias_heap,
        marker="s",
        label="Heap Sort"
    )

    eixos[0][1].plot(
        posicoes,
        medias_shell,
        marker="^",
        label="Shell Sort"
    )

    eixos[0][1].set_title(
        "Gráfico de Linhas — Escala Logarítmica"
    )

    configurar_grafico_linhas(
        eixos[0][1],
        escala_logaritmica=True
    )


    # ========================================================
    # Posições utilizadas pelos gráficos de barras
    # ========================================================

    largura = 0.22

    posicoes_radix = []
    posicoes_heap = []
    posicoes_shell = []


    # Desloca as barras para que fiquem lado a lado.
    for i in range(len(posicoes)):

        posicoes_radix.append(
            posicoes[i] - largura
        )

        posicoes_heap.append(
            posicoes[i]
        )

        posicoes_shell.append(
            posicoes[i] + largura
        )


    # ========================================================
    # Gráfico 3 - Barras em escala normal
    # ========================================================

    eixos[1][0].bar(
        posicoes_radix,
        medias_radix,
        largura,
        yerr=desvios_radix,
        capsize=5,
        label="Radix Sort"
    )

    eixos[1][0].bar(
        posicoes_heap,
        medias_heap,
        largura,
        yerr=desvios_heap,
        capsize=5,
        label="Heap Sort"
    )

    eixos[1][0].bar(
        posicoes_shell,
        medias_shell,
        largura,
        yerr=desvios_shell,
        capsize=5,
        label="Shell Sort"
    )

    eixos[1][0].set_title(
        "Gráfico de Barras — Escala Normal"
    )

    configurar_grafico_barras(
        eixos[1][0],
        escala_logaritmica=False
    )


    # ========================================================
    # Gráfico 4 - Barras em escala logarítmica
    # ========================================================

    eixos[1][1].bar(
        posicoes_radix,
        medias_radix,
        largura,
        yerr=desvios_radix,
        capsize=5,
        label="Radix Sort"
    )

    eixos[1][1].bar(
        posicoes_heap,
        medias_heap,
        largura,
        yerr=desvios_heap,
        capsize=5,
        label="Heap Sort"
    )

    eixos[1][1].bar(
        posicoes_shell,
        medias_shell,
        largura,
        yerr=desvios_shell,
        capsize=5,
        label="Shell Sort"
    )

    eixos[1][1].set_title(
        "Gráfico de Barras — Escala Logarítmica"
    )

    configurar_grafico_barras(
        eixos[1][1],
        escala_logaritmica=True
    )


    # Título geral dos quatro gráficos.
    figura.suptitle(
        titulo_geral
    )


    # Ajusta o espaço entre os elementos da figura.
    plt.tight_layout()


    caminho = (
        diretorio_graficos /
        nome_arquivo
    )


    plt.savefig(
        caminho,
        dpi=300
    )


    plt.close(
        figura
    )


# ============================================================
# Programa principal
# ============================================================

def main():

    gerar_graficos(
        "decrescente",
        "Comparação entre os três algoritmos — Entrada Decrescente — Python",
        "comparison_python_decrescente.png"
    )

    gerar_graficos(
        "crescente",
        "Comparação entre os três algoritmos — Entrada Crescente — Python",
        "comparison_python_crescente.png"
    )

    gerar_graficos(
        "aleatoria",
        "Comparação entre os três algoritmos — Entrada Aleatória — Python",
        "comparison_python_aleatoria.png"
    )


    print(
        "Gráficos de Python gerados com sucesso."
    )

    print(
        "Arquivos salvos em:",
        diretorio_graficos
    )


if __name__ == "__main__":
    main()

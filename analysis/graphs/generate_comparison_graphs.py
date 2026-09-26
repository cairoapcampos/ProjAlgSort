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


# Identifica a implementação de cada arquivo.
dados_python["implementacao"] = "Python"
dados_cpp["implementacao"] = "Cpp"
dados_pycpp["implementacao"] = "PyCpp"


# Junta os três conjuntos de resultados.
dados = pd.concat(
    [
        dados_python,
        dados_cpp,
        dados_pycpp
    ],
    ignore_index=True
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
# Configuração
# ============================================================

implementacoes = [
    "Python",
    "Cpp",
    "PyCpp"
]


marcadores = {
    "Python": "o",
    "Cpp": "s",
    "PyCpp": "^"
}


# ============================================================
# Funções auxiliares
# ============================================================

def obter_resultados(
    nome_algoritmo,
    tipo_entrada,
    implementacao
):

    dados_filtrados = dados[
        (dados["algoritmo"] == nome_algoritmo) &
        (dados["entrada"] == tipo_entrada) &
        (dados["implementacao"] == implementacao)
    ].copy()


    dados_filtrados = dados_filtrados.sort_values(
        by="n"
    )


    medias = dados_filtrados[
        "media_ms"
    ].tolist()


    desvios = dados_filtrados[
        "desvio_padrao_ms"
    ].tolist()


    return medias, desvios


def configurar_grafico_linhas(
    eixo,
    escala_logaritmica=False
):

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


    if escala_logaritmica:

        eixo.set_yscale(
            "log"
        )

    else:

        eixo.yaxis.set_major_locator(
            MaxNLocator(nbins=10)
        )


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


    if escala_logaritmica:

        eixo.set_yscale(
            "log"
        )

    else:

        eixo.yaxis.set_major_locator(
            MaxNLocator(nbins=10)
        )


    eixo.grid(
        axis="y"
    )


    eixo.legend()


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
# Geração dos quatro gráficos comparativos
# ============================================================

def gerar_graficos(
    nome_algoritmo,
    tipo_entrada
):

    resultados = {}


    for implementacao in implementacoes:

        medias, desvios = obter_resultados(
            nome_algoritmo,
            tipo_entrada,
            implementacao
        )


        resultados[implementacao] = {
            "medias": medias,
            "desvios": desvios
        }


    # Verifica se os três arquivos possuem todos os tamanhos.
    for implementacao in implementacoes:

        if len(
            resultados[implementacao]["medias"]
        ) != len(tamanhos):

            raise RuntimeError(
                "Quantidade incorreta de resultados para "
                f"{implementacao}, {nome_algoritmo}, "
                f"{tipo_entrada}."
            )


    figura, eixos = plt.subplots(
        2,
        2,
        figsize=(18, 10)
    )


    # ========================================================
    # Gráfico 1 - Linhas em escala normal
    # ========================================================

    for implementacao in implementacoes:

        eixos[0][0].plot(
            posicoes,
            resultados[implementacao]["medias"],
            marker=marcadores[implementacao],
            label=implementacao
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

    for implementacao in implementacoes:

        eixos[0][1].plot(
            posicoes,
            resultados[implementacao]["medias"],
            marker=marcadores[implementacao],
            label=implementacao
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


    posicoes_python = []
    posicoes_cpp = []
    posicoes_pycpp = []


    for i in range(len(posicoes)):

        posicoes_python.append(
            posicoes[i] - largura
        )

        posicoes_cpp.append(
            posicoes[i]
        )

        posicoes_pycpp.append(
            posicoes[i] + largura
        )


    posicoes_barras = {
        "Python": posicoes_python,
        "Cpp": posicoes_cpp,
        "PyCpp": posicoes_pycpp
    }


    # ========================================================
    # Gráfico 3 - Barras em escala normal
    # ========================================================

    for implementacao in implementacoes:

        eixos[1][0].bar(
            posicoes_barras[implementacao],
            resultados[implementacao]["medias"],
            largura,
            yerr=resultados[implementacao]["desvios"],
            capsize=5,
            label=implementacao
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

    for implementacao in implementacoes:

        eixos[1][1].bar(
            posicoes_barras[implementacao],
            resultados[implementacao]["medias"],
            largura,
            yerr=resultados[implementacao]["desvios"],
            capsize=5,
            label=implementacao
        )


    eixos[1][1].set_title(
        "Gráfico de Barras — Escala Logarítmica"
    )


    configurar_grafico_barras(
        eixos[1][1],
        escala_logaritmica=True
    )


    # ========================================================
    # Título geral
    # ========================================================

    nome_entrada = formatar_nome_entrada(
        tipo_entrada
    )


    figura.suptitle(
        f"{nome_algoritmo} — "
        f"Comparação Python × Cpp × PyCpp — "
        f"Entrada {nome_entrada}"
    )


    plt.tight_layout()


    nome_algoritmo_arquivo = formatar_nome_algoritmo(
        nome_algoritmo
    )


    caminho = (
        diretorio_graficos /
        (
            "comparison_implementations_"
            f"{nome_algoritmo_arquivo}_"
            f"{tipo_entrada}.png"
        )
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

            gerar_graficos(
                nome_algoritmo,
                tipo_entrada
            )


    print(
        "Gráficos comparativos entre Python, Cpp e PyCpp "
        "gerados com sucesso."
    )

    print(
        "Arquivos salvos em:",
        diretorio_graficos
    )


if __name__ == "__main__":
    main()

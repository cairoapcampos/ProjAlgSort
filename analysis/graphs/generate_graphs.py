import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import MaxNLocator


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


arquivo_config = (
    diretorio_projeto /
    "config" /
    "config.json"
)


# ============================================================
# Configuração do experimento
# ============================================================

with open(
    arquivo_config,
    "r",
    encoding="utf-8"
) as arquivo:

    configuracao = json.load(
        arquivo
    )


tamanhos = sorted(
    configuracao[
        "tamanhos"
    ]
)


tipos_entrada = configuracao[
    "tipos_entrada"
]


algoritmos_configurados = configuracao[
    "algoritmos"
]


if len(algoritmos_configurados) == 0:

    raise RuntimeError(
        "Nenhum algoritmo foi configurado para o experimento."
    )


# ============================================================
# Implementação analisada
# ============================================================

if len(sys.argv) != 2:

    raise RuntimeError(
        "Informe a implementação: "
        "python, cpp ou pycpp."
    )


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
# Diretórios e arquivos
# ============================================================

diretorio_graficos = (
    diretorio_projeto /
    "graphs" /
    implementacao
)


arquivo_resumo = (
    diretorio_summaries /
    f"summary_{implementacao}.csv"
)


# ============================================================
# Leitura dos resultados
# ============================================================

dados = pd.read_csv(
    arquivo_resumo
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

def obter_resultados(
    tipo_entrada,
    nome_algoritmo
):

    dados_algoritmo = dados[
        (dados["entrada"] == tipo_entrada) &
        (dados["algoritmo"] == nome_algoritmo)
    ].copy()


    dados_algoritmo = dados_algoritmo.sort_values(
        by="n"
    )


    if dados_algoritmo.empty:

        raise RuntimeError(
            "Não foram encontrados resultados para "
            f"{nome_algoritmo} - {tipo_entrada}."
        )


    tamanhos_algoritmo = dados_algoritmo[
        "n"
    ].tolist()


    medias = dados_algoritmo[
        "media_ms"
    ].tolist()


    desvios = dados_algoritmo[
        "desvio_padrao_ms"
    ].tolist()


    return (
        tamanhos_algoritmo,
        medias,
        desvios
    )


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

    resultados_algoritmos = []


    marcadores = [
        "o",
        "s",
        "^",
        "D",
        "v",
        "P",
        "X"
    ]


    for indice, algoritmo_configurado in enumerate(
        algoritmos_configurados
    ):

        nome_algoritmo = algoritmo_configurado[
            "nome"
        ]


        (
            tamanhos_algoritmo,
            medias,
            desvios
        ) = obter_resultados(
            tipo_entrada,
            nome_algoritmo
        )


        if tamanhos_algoritmo != tamanhos:

            raise RuntimeError(
                "Os tamanhos das entradas não correspondem "
                f"à configuração para o algoritmo {nome_algoritmo}."
            )


        resultados_algoritmos.append(
            {
                "nome": nome_algoritmo,
                "medias": medias,
                "desvios": desvios,
                "marcador": marcadores[
                    indice %
                    len(marcadores)
                ]
            }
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

    for resultado in resultados_algoritmos:

        eixos[0][0].plot(
            posicoes,
            resultado["medias"],
            marker=resultado["marcador"],
            label=resultado["nome"]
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

    for resultado in resultados_algoritmos:

        eixos[0][1].plot(
            posicoes,
            resultado["medias"],
            marker=resultado["marcador"],
            label=resultado["nome"]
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

    quantidade_algoritmos = len(
        resultados_algoritmos
    )


    largura = min(
        0.22,
        0.8 /
        quantidade_algoritmos
    )


    for indice, resultado in enumerate(
        resultados_algoritmos
    ):

        deslocamento = (
            indice -
            (
                quantidade_algoritmos -
                1
            ) /
            2
        ) * largura


        resultado["posicoes_barras"] = [
            posicao +
            deslocamento
            for posicao in posicoes
        ]


    # ========================================================
    # Gráfico 3 - Barras em escala normal
    # ========================================================

    for resultado in resultados_algoritmos:

        eixos[1][0].bar(
            resultado["posicoes_barras"],
            resultado["medias"],
            largura,
            yerr=resultado["desvios"],
            capsize=5,
            label=resultado["nome"]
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

    for resultado in resultados_algoritmos:

        eixos[1][1].bar(
            resultado["posicoes_barras"],
            resultado["medias"],
            largura,
            yerr=resultado["desvios"],
            capsize=5,
            label=resultado["nome"]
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

    for tipo_entrada in tipos_entrada:

        nome_entrada = formatar_nome_entrada(
            tipo_entrada
        )


        gerar_graficos(
            tipo_entrada,
            (
                "Comparação entre os algoritmos — "
                f"Entrada {nome_entrada} — {rotulo}"
            ),
            (
                f"comparison_{implementacao}_"
                f"{tipo_entrada}.png"
            )
        )


    print(
        f"Gráficos de {rotulo} gerados com sucesso."
    )


    print(
        "Arquivos salvos em:",
        diretorio_graficos
    )


if __name__ == "__main__":
    main()

import json
import math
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


# A implementação e a pasta da rodada são informadas pelo play.sh.
if len(sys.argv) != 3:

    raise RuntimeError(
        "Informe a implementação e o diretório da rodada."
    )


diretorio_rodada = Path(
    sys.argv[2]
).resolve()


diretorio_summaries = (
    diretorio_rodada /
    "results" /
    "summaries"
)


# O arquivo principal de configuração continua sendo utilizado
# normalmente pelo projeto.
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
    diretorio_rodada /
    "graphs" /
    "algorithm_comparison" /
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


    if tipo_entrada == "reversao_bit":

        return "Reversão de Bit"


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

# ============================================================
# Geração das figuras comparativas
# ============================================================

def gerar_figura(
    escala_logaritmica,
    nome_arquivo
):

    # Organiza os tipos de entrada em duas colunas.
    quantidade_colunas = 2

    quantidade_linhas = math.ceil(
        len(tipos_entrada) /
        quantidade_colunas
    )


    figura, eixos = plt.subplots(
        quantidade_linhas,
        quantidade_colunas,
        figsize=(
            16,
            5 * quantidade_linhas
        ),
        squeeze=False
    )


    eixos_lista = eixos.flatten()


    # Marcadores usados para diferenciar os algoritmos.
    marcadores = [
        "o",
        "s",
        "^",
        "D",
        "v",
        "P",
        "X"
    ]


    for indice_entrada, tipo_entrada in enumerate(
        tipos_entrada
    ):

        eixo = eixos_lista[
            indice_entrada
        ]


        for indice_algoritmo, algoritmo_configurado in enumerate(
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


            eixo.plot(
                posicoes,
                medias,
                marker=marcadores[
                    indice_algoritmo %
                    len(marcadores)
                ],
                label=nome_algoritmo
            )


        nome_entrada = formatar_nome_entrada(
            tipo_entrada
        )


        eixo.set_title(
            f"Entrada {nome_entrada}"
        )


        configurar_grafico_linhas(
            eixo,
            escala_logaritmica=escala_logaritmica
        )


    # Oculta eixos não utilizados caso a quantidade de tipos
    # de entrada não complete a última linha da figura.
    for indice_eixo in range(
        len(tipos_entrada),
        len(eixos_lista)
    ):

        eixos_lista[
            indice_eixo
        ].set_visible(
            False
        )


    if escala_logaritmica:

        nome_escala = "Escala Logarítmica"

    else:

        nome_escala = "Escala Normal"


    figura.suptitle(
        (
            "Comparação entre os algoritmos — "
            f"{rotulo} — {nome_escala}"
        )
    )


    plt.tight_layout(
        rect=[
            0,
            0,
            1,
            0.95
        ]
    )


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

    gerar_figura(
        escala_logaritmica=False,
        nome_arquivo=(
            (
                "graph_algorithm_comparison_"
                f"{implementacao}_normal.png"
            )
        )
    )


    gerar_figura(
        escala_logaritmica=True,
        nome_arquivo=(
            (
                "graph_algorithm_comparison_"
                f"{implementacao}_log.png"
            )
        )
    )


    print(
        f"Gráficos de comparação entre algoritmos para {rotulo} gerados com sucesso."
    )


    # Exibe o caminho a partir da pasta raiz do projeto.
    caminho_exibicao = (
        Path(diretorio_projeto.name) /
        diretorio_graficos.relative_to(
            diretorio_projeto
        )
    )

    print(
        "Arquivos salvos em:",
        caminho_exibicao
    )


if __name__ == "__main__":
    main()

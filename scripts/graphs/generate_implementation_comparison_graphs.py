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


# A pasta da rodada é informada pelo play.sh.
if len(sys.argv) != 2:

    raise RuntimeError(
        "Informe o diretório da rodada."
    )


diretorio_rodada = Path(
    sys.argv[1]
).resolve()


diretorio_summaries = (
    diretorio_rodada /
    "results" /
    "summaries"
)


diretorio_graficos = (
    diretorio_rodada /
    "graphs" /
    "implementation_comparison"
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
# Arquivos
# ============================================================

arquivo_python = (
    diretorio_summaries /
    "summary_python.csv"
)

arquivo_pycpp = (
    diretorio_summaries /
    "summary_pycpp.csv"
)

arquivo_cpp = (
    diretorio_summaries /
    "summary_cpp.csv"
)


# ============================================================
# Leitura dos resultados
# ============================================================

dados_python = pd.read_csv(
    arquivo_python
)

dados_pycpp = pd.read_csv(
    arquivo_pycpp
)

dados_cpp = pd.read_csv(
    arquivo_cpp
)


# Identifica a implementação de cada arquivo.
dados_python["implementacao"] = "Python"
dados_pycpp["implementacao"] = "PyCpp"
dados_cpp["implementacao"] = "Cpp"


# Junta os três conjuntos de resultados.
dados = pd.concat(
    [
        dados_python,
        dados_pycpp,
        dados_cpp
    ],
    ignore_index=True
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
    "PyCpp",
    "Cpp"
]


marcadores = {
    "Python": "o",
    "PyCpp": "^",
    "Cpp": "s"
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


    if dados_filtrados.empty:

        raise RuntimeError(
            "Não foram encontrados resultados para "
            f"{implementacao}, {nome_algoritmo}, "
            f"{tipo_entrada}."
        )


    tamanhos_resultados = dados_filtrados[
        "n"
    ].tolist()


    medias = dados_filtrados[
        "media_ms"
    ].tolist()


    desvios = dados_filtrados[
        "desvio_padrao_ms"
    ].tolist()


    return (
        tamanhos_resultados,
        medias,
        desvios
    )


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


def formatar_nome_algoritmo(
    nome_algoritmo
):

    return (
        nome_algoritmo
        .lower()
        .replace(" ", "_")
    )


# ============================================================
# Geração das figuras comparativas
# ============================================================

def gerar_figura(
    nome_algoritmo,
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

    for indice_entrada, tipo_entrada in enumerate(
        tipos_entrada
    ):

        eixo = eixos_lista[
            indice_entrada
        ]


        for implementacao in implementacoes:

            (
                tamanhos_resultados,
                medias,
                desvios
            ) = obter_resultados(
                nome_algoritmo,
                tipo_entrada,
                implementacao
            )


            if tamanhos_resultados != tamanhos:

                raise RuntimeError(
                    "Os tamanhos das entradas não correspondem "
                    f"à configuração para {implementacao}, "
                    f"{nome_algoritmo}, {tipo_entrada}."
                )


            eixo.plot(
                posicoes,
                medias,
                marker=marcadores[
                    implementacao
                ],
                label=implementacao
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
            f"{nome_algoritmo} — "
            "Comparação Python × PyCpp × Cpp — "
            f"{nome_escala}"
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


    nome_algoritmo_arquivo = formatar_nome_algoritmo(
        nome_algoritmo
    )


    diretorio_algoritmo = (
        diretorio_graficos /
        nome_algoritmo_arquivo
    )


    diretorio_algoritmo.mkdir(
        parents=True,
        exist_ok=True
    )


    caminho = (
        diretorio_algoritmo /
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

    for algoritmo_configurado in algoritmos_configurados:

        nome_algoritmo = algoritmo_configurado[
            "nome"
        ]


        nome_algoritmo_arquivo = formatar_nome_algoritmo(
            nome_algoritmo
        )


        gerar_figura(
            nome_algoritmo,
            escala_logaritmica=False,
            nome_arquivo=(
                "graph_implementation_comparison_"
                f"{nome_algoritmo_arquivo}_normal.png"
            )
        )


        gerar_figura(
            nome_algoritmo,
            escala_logaritmica=True,
            nome_arquivo=(
                "graph_implementation_comparison_"
                f"{nome_algoritmo_arquivo}_log.png"
            )
        )


    print(
        "Gráficos comparativos entre Python, PyCpp e Cpp "
        "gerados com sucesso."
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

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


# A implementação e a pasta da rodada são informadas pelo play.sh.
if len(sys.argv) != 3:

    raise RuntimeError(
        "Informe a implementação e o diretório da rodada."
    )


implementacao = sys.argv[1].lower()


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


if len(tipos_entrada) == 0:

    raise RuntimeError(
        "Nenhum tipo de entrada foi configurado para o experimento."
    )


# ============================================================
# Implementação analisada
# ============================================================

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
    "input_comparison" /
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


posicoes = list(
    range(len(tamanhos))
)


diretorio_graficos.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# Configuração visual
# ============================================================

marcadores = [
    "o",
    "s",
    "^",
    "D",
    "v",
    "P",
    "X"
]


# ============================================================
# Funções auxiliares
# ============================================================

def obter_resultados(
    nome_algoritmo,
    tipo_entrada
):

    dados_filtrados = dados[
        (dados["algoritmo"] == nome_algoritmo) &
        (dados["entrada"] == tipo_entrada)
    ].copy()


    dados_filtrados = dados_filtrados.sort_values(
        by="n"
    )


    if dados_filtrados.empty:

        raise RuntimeError(
            "Não foram encontrados resultados para "
            f"{nome_algoritmo} - {tipo_entrada}."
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


    if tamanhos_resultados != tamanhos:

        raise RuntimeError(
            "Os tamanhos das entradas não correspondem "
            f"à configuração para {nome_algoritmo} - "
            f"{tipo_entrada}."
        )


    return (
        tamanhos_resultados,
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


def formatar_nome_algoritmo(
    nome_algoritmo
):

    return (
        nome_algoritmo
        .lower()
        .replace(" ", "_")
    )


def configurar_grafico(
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


# ============================================================
# Geração dos gráficos por algoritmo e implementação
# ============================================================

def gerar_grafico(
    nome_algoritmo,
    escala_logaritmica,
    nome_arquivo
):

    figura, eixo = plt.subplots(
        figsize=(
            10,
            6
        )
    )


    for indice_entrada, tipo_entrada in enumerate(
        tipos_entrada
    ):

        (
            tamanhos_resultados,
            medias,
            desvios
        ) = obter_resultados(
            nome_algoritmo,
            tipo_entrada
        )


        nome_entrada = formatar_nome_entrada(
            tipo_entrada
        )


        eixo.plot(
            posicoes,
            medias,
            marker=marcadores[
                indice_entrada %
                len(marcadores)
            ],
            label=nome_entrada
        )


    configurar_grafico(
        eixo,
        escala_logaritmica=escala_logaritmica
    )


    if escala_logaritmica:

        nome_escala = "Escala Logarítmica"

    else:

        nome_escala = "Escala Normal"


    eixo.set_title(
        f"{nome_algoritmo} — "
        f"{rotulo} — "
        f"Comparação entre Tipos de Entrada — "
        f"{nome_escala}"
    )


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

    for algoritmo_configurado in algoritmos_configurados:

        nome_algoritmo = algoritmo_configurado[
            "nome"
        ]


        nome_algoritmo_arquivo = formatar_nome_algoritmo(
            nome_algoritmo
        )


        gerar_grafico(
            nome_algoritmo,
            escala_logaritmica=False,
            nome_arquivo=(
                "graph_input_comparison_"
                f"{nome_algoritmo_arquivo}_"
                f"{implementacao}_normal.png"
            )
        )


        gerar_grafico(
            nome_algoritmo,
            escala_logaritmica=True,
            nome_arquivo=(
                "graph_input_comparison_"
                f"{nome_algoritmo_arquivo}_"
                f"{implementacao}_log.png"
            )
        )


    print(
        f"Gráficos comparativos entre tipos de entrada "
        f"para {rotulo} gerados com sucesso."
    )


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

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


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

diretorio_tabelas = (
    diretorio_rodada /
    "tables" /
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


diretorio_tabelas.mkdir(
    parents=True,
    exist_ok=True
)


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


    if tamanhos_resultados != tamanhos:

        raise RuntimeError(
            "Os tamanhos das entradas não correspondem "
            f"à configuração para {nome_algoritmo} - "
            f"{tipo_entrada}."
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
# Geração das tabelas por algoritmo e implementação
# ============================================================

def gerar_tabela(
    nome_algoritmo
):

    resultados_entradas = []


    for tipo_entrada in tipos_entrada:

        dados_entrada = obter_resultados(
            nome_algoritmo,
            tipo_entrada
        )


        resultados_entradas.append(
            (
                tipo_entrada,
                dados_entrada
            )
        )


    linhas = []


    for i in range(
        len(tamanhos)
    ):

        linha = [
            f"{tamanhos[i]}"
        ]


        for _, dados_entrada in resultados_entradas:

            linha.append(
                f"{dados_entrada.iloc[i]['media_ms']:.6f}"
            )


            linha.append(
                f"{dados_entrada.iloc[i]['desvio_padrao_ms']:.6f}"
            )


        linhas.append(
            linha
        )


    colunas = [
        "Tamanho da\nEntrada (n)"
    ]


    for _ in resultados_entradas:

        colunas.append(
            "Tempo Médio de\nExecução (ms)"
        )


        colunas.append(
            "Desvio Padrão\n(ms)"
        )


    quantidade_entradas = len(
        resultados_entradas
    )


    largura_figura = max(
        18,
        4 * quantidade_entradas + 4
    )


    figura, eixo = plt.subplots(
        figsize=(
            largura_figura,
            5
        )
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


    largura_tamanho = 0.14


    largura_dados = (
        (1.0 - largura_tamanho) /
        (
            2 *
            quantidade_entradas
        )
    )


    larguras = [
        largura_tamanho
    ]


    for _ in resultados_entradas:

        larguras.append(
            largura_dados
        )


        larguras.append(
            largura_dados
        )


    quantidade_linhas = len(
        linhas
    )


    for coluna, largura in enumerate(
        larguras
    ):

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

    for (
        linha,
        coluna
    ), celula in tabela.get_celld().items():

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
    # Cabeçalhos superiores dos tipos de entrada
    # ========================================================

    largura_grupo = (
        2 *
        largura_dados
    )


    for indice, (
        tipo_entrada,
        _
    ) in enumerate(
        resultados_entradas
    ):

        posicao_x = (
            largura_tamanho +
            (
                indice +
                0.5
            ) *
            largura_grupo
        )


        nome_entrada = formatar_nome_entrada(
            tipo_entrada
        )


        eixo.text(
            posicao_x,
            0.86,
            nome_entrada,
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
    # Título e arquivo
    # ========================================================

    eixo.set_title(
        f"{nome_algoritmo} — "
        f"Comparação entre Tipos de Entrada — "
        f"{rotulo}",
        pad=35
    )


    plt.tight_layout()


    nome_algoritmo_arquivo = formatar_nome_algoritmo(
        nome_algoritmo
    )


    caminho = (
        diretorio_tabelas /
        (
            "table_input_comparison_"
            f"{nome_algoritmo_arquivo}_"
            f"{implementacao}.png"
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

    for algoritmo_configurado in algoritmos_configurados:

        nome_algoritmo = algoritmo_configurado[
            "nome"
        ]


        gerar_tabela(
            nome_algoritmo
        )


    print(
        f"Tabelas comparativas entre tipos de entrada "
        f"para {rotulo} geradas com sucesso."
    )


    caminho_exibicao = (
        Path(diretorio_projeto.name) /
        diretorio_tabelas.relative_to(
            diretorio_projeto
        )
    )


    print(
        "Arquivos salvos em:",
        caminho_exibicao
    )


if __name__ == "__main__":
    main()

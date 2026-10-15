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

diretorio_tabelas = (
    diretorio_rodada /
    "tables" /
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


# Cria a pasta de tabelas caso ela ainda não exista.
diretorio_tabelas.mkdir(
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


    return dados_algoritmo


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


# ============================================================
# Geração das tabelas
# ============================================================

def gerar_tabela(
    tipo_entrada
):

    nome_entrada = formatar_nome_entrada(
        tipo_entrada
    )


    resultados_algoritmos = []


    for algoritmo_configurado in algoritmos_configurados:

        nome_algoritmo = algoritmo_configurado[
            "nome"
        ]


        dados_algoritmo = obter_resultados(
            tipo_entrada,
            nome_algoritmo
        )


        if dados_algoritmo.empty:

            raise RuntimeError(
                "Não foram encontrados resultados para "
                f"{nome_algoritmo} - {tipo_entrada}."
            )


        resultados_algoritmos.append(
            (
                nome_algoritmo,
                dados_algoritmo
            )
        )


    tamanhos = resultados_algoritmos[
        0
    ][1]["n"].tolist()


    for nome_algoritmo, dados_algoritmo in resultados_algoritmos:

        if tamanhos != dados_algoritmo["n"].tolist():

            raise RuntimeError(
                "Os tamanhos das entradas não são iguais "
                f"para o algoritmo {nome_algoritmo}."
            )


    linhas = []


    for i in range(
        len(tamanhos)
    ):

        linha = [
            f"{tamanhos[i]}"
        ]


        for _, dados_algoritmo in resultados_algoritmos:

            linha.append(
                f"{dados_algoritmo.iloc[i]['media_ms']:.6f}"
            )


            linha.append(
                f"{dados_algoritmo.iloc[i]['desvio_padrao_ms']:.6f}"
            )


        linhas.append(
            linha
        )


    colunas = [
        "Tamanho da\nEntrada (n)"
    ]


    for _ in resultados_algoritmos:

        colunas.append(
            "Tempo Médio de\nExecução (ms)"
        )


        colunas.append(
            "Desvio Padrão\n(ms)"
        )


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


    largura_tamanho = 0.16


    largura_dados = (
        (1.0 - largura_tamanho) /
        (
            2 *
            len(resultados_algoritmos)
        )
    )


    larguras = [
        largura_tamanho
    ]


    for _ in resultados_algoritmos:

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
    # Cabeçalhos superiores dos algoritmos
    # ========================================================

    largura_grupo = (
        2 *
        largura_dados
    )


    for indice, (
        nome_algoritmo,
        _
    ) in enumerate(
        resultados_algoritmos
    ):

        posicao_x = (
            largura_tamanho +
            (
                indice +
                0.5
            ) *
            largura_grupo
        )


        eixo.text(
            posicao_x,
            0.86,
            f"{nome_algoritmo} - Entrada {nome_entrada}",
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


    plt.tight_layout()


    caminho = (
        diretorio_tabelas /
        (
            "table_algorithm_comparison_"
            f"{implementacao}_"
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

    for tipo_entrada in tipos_entrada:

        gerar_tabela(
            tipo_entrada
        )


    print(
        f"Tabelas de comparação entre algoritmos para {rotulo} geradas com sucesso."
    )


    # Exibe o caminho a partir da pasta raiz do projeto.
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

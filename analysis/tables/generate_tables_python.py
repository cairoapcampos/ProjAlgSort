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


# Cria a pasta de tabelas caso ela ainda não exista.
diretorio_tabelas.mkdir(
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

    return dados_algoritmo


def formatar_nome_entrada(tipo_entrada):

    if tipo_entrada == "crescente":
        return "Crescente"

    if tipo_entrada == "decrescente":
        return "Decrescente"

    if tipo_entrada == "aleatoria":
        return "Aleatória"

    return tipo_entrada


# ============================================================
# Geração das tabelas
# ============================================================

def gerar_tabela(tipo_entrada):

    nome_entrada = formatar_nome_entrada(
        tipo_entrada
    )


    dados_radix = obter_resultados(
        tipo_entrada,
        "Radix Sort"
    )

    dados_heap = obter_resultados(
        tipo_entrada,
        "Heap Sort"
    )

    dados_shell = obter_resultados(
        tipo_entrada,
        "Shell Sort"
    )


    tamanhos = dados_radix[
        "n"
    ].tolist()


    linhas = []


    for i in range(len(tamanhos)):

        linhas.append([
            f"{tamanhos[i]}",
            f"{dados_radix.iloc[i]['media_ms']:.6f}",
            f"{dados_radix.iloc[i]['desvio_padrao_ms']:.6f}",
            f"{dados_heap.iloc[i]['media_ms']:.6f}",
            f"{dados_heap.iloc[i]['desvio_padrao_ms']:.6f}",
            f"{dados_shell.iloc[i]['media_ms']:.6f}",
            f"{dados_shell.iloc[i]['desvio_padrao_ms']:.6f}"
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
    # Cabeçalhos superiores dos algoritmos
    # ========================================================

    eixo.text(
        0.30,
        0.86,
        f"Radix Sort - Entrada {nome_entrada}",
        ha="center",
        va="center",
        transform=eixo.transAxes
    )

    eixo.text(
        0.58,
        0.86,
        f"Heap Sort - Entrada {nome_entrada}",
        ha="center",
        va="center",
        transform=eixo.transAxes
    )

    eixo.text(
        0.86,
        0.86,
        f"Shell Sort - Entrada {nome_entrada}",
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
        f"table_python_{tipo_entrada}.png"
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

    gerar_tabela(
        "decrescente"
    )

    gerar_tabela(
        "crescente"
    )

    gerar_tabela(
        "aleatoria"
    )


    print(
        "Tabelas de Python geradas com sucesso."
    )

    print(
        "Arquivos salvos em:",
        diretorio_tabelas
    )


if __name__ == "__main__":
    main()

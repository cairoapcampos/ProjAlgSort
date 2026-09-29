import csv
import json
import random
from pathlib import Path


# ============================================================
# Diretórios do projeto
# ============================================================

# Diretório onde este arquivo está localizado.
diretorio_entrada = Path(__file__).resolve().parent

# Diretório raiz do projeto.
diretorio_projeto = diretorio_entrada.parent

# Arquivo de configuração do experimento.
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


tamanhos = configuracao[
    "tamanhos"
]

tipos_entrada = configuracao[
    "tipos_entrada"
]

semente_aleatoria = configuracao[
    "semente_aleatoria"
]


# ============================================================
# Salvamento das entradas
# ============================================================

def salvar_entrada(nome_arquivo, A):

    caminho = (
        diretorio_entrada /
        nome_arquivo
    )

    with open(
        caminho,
        "w",
        newline=""
    ) as arquivo:

        escritor = csv.writer(
            arquivo
        )

        for valor in A:

            escritor.writerow([
                valor
            ])


# ============================================================
# Geração das entradas
# ============================================================

for n in tamanhos:

    # ========================================================
    # Entrada crescente
    # ========================================================

    if "crescente" in tipos_entrada:

        A = list(
            range(1, n + 1)
        )

        salvar_entrada(
            f"crescente_{n}.csv",
            A
        )


    # ========================================================
    # Entrada decrescente
    # ========================================================

    if "decrescente" in tipos_entrada:

        A = list(
            range(n, 0, -1)
        )

        salvar_entrada(
            f"decrescente_{n}.csv",
            A
        )


    # ========================================================
    # Entrada aleatória
    # ========================================================

    if "aleatoria" in tipos_entrada:

        A = list(
            range(1, n + 1)
        )

        gerador = random.Random(
            semente_aleatoria
        )

        gerador.shuffle(
            A
        )

        salvar_entrada(
            f"aleatoria_{n}.csv",
            A
        )


print(
    "Entradas geradas com sucesso."
)

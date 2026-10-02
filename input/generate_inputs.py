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
# Entrada bit-reversal
# ============================================================

def eh_potencia_de_2(n):

    return (
        n > 0
        and (n & (n - 1)) == 0
    )


def gerar_bit_reversal(n):

    if not eh_potencia_de_2(n):

        raise ValueError(
            "A entrada bit_reversal exige "
            "tamanho que seja potência de 2."
        )

    quantidade_bits = (
        n.bit_length() - 1
    )

    A = []

    for i in range(n):

        binario = format(
            i,
            f"0{quantidade_bits}b"
        )

        binario_invertido = (
            binario[::-1]
        )

        indice_invertido = int(
            binario_invertido,
            2
        )

        A.append(
            indice_invertido + 1
        )

    return A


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



    # ========================================================
    # Entrada bit-reversal
    # ========================================================

    if "bit_reversal" in tipos_entrada:

        A = gerar_bit_reversal(
            n
        )

        salvar_entrada(
            f"bit_reversal_{n}.csv",
            A
        )



print(
    "Entradas geradas com sucesso."
)

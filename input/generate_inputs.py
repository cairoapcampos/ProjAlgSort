import csv
import random
from pathlib import Path


tamanhos = [
    100,
    1000,
    10000,
    100000
]


# Diretório onde este arquivo está localizado
diretorio_entrada = Path(__file__).resolve().parent


def salvar_entrada(nome_arquivo, A):
    caminho = diretorio_entrada / nome_arquivo

    with open(caminho, "w", newline="") as arquivo:
        escritor = csv.writer(arquivo)

        for valor in A:
            escritor.writerow([valor])


for n in tamanhos:

    # Entrada crescente
    A = list(range(1, n + 1))

    salvar_entrada(
        f"crescente_{n}.csv",
        A
    )


    # Entrada decrescente
    A = list(range(n, 0, -1))

    salvar_entrada(
        f"decrescente_{n}.csv",
        A
    )


    # Entrada aleatória
    A = list(range(1, n + 1))

    gerador = random.Random(42)
    gerador.shuffle(A)

    salvar_entrada(
        f"aleatoria_{n}.csv",
        A
    )


print("Entradas geradas com sucesso.")

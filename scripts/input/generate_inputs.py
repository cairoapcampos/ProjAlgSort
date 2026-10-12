import csv
import json
import random
import sys
from pathlib import Path


# ============================================================
# Diretórios do projeto
# ============================================================

# Diretório onde este arquivo está localizado.
diretorio_atual = Path(__file__).resolve().parent

# Diretório raiz do projeto.
# O arquivo está em scripts/input/, por isso são necessários
# dois níveis acima para chegar à raiz.
diretorio_projeto = (
    diretorio_atual
    .parent
    .parent
)

# A pasta da rodada é informada pelo play.sh.
if len(sys.argv) != 2:

    raise RuntimeError(
        "Informe o diretório da rodada."
    )


diretorio_rodada = Path(
    sys.argv[1]
).resolve()


# As entradas desta execução são gravadas dentro da rodada.
diretorio_entradas = (
    diretorio_rodada /
    "input"
)


diretorio_entradas.mkdir(
    parents=True,
    exist_ok=True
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

# Salva os valores da entrada em um arquivo CSV, um valor por linha.
def salvar_entrada(nome_arquivo, A):


    caminho = (
        diretorio_entradas /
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
# Entrada Reversão de Bit
# ============================================================

# Retorna se n é positivo e uma potência de 2.
def eh_potencia_de_2(n):

    return (
        n > 0
        and (n & (n - 1)) == 0
    )


# Gera uma permutação com reversão dos bits e valores de 1 até n.
def gerar_reversao_bit(n):

    if not eh_potencia_de_2(n):

        raise ValueError(
            "A entrada reversao_bit exige "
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
    # Entrada Reversão de Bit
    # ========================================================

    if "reversao_bit" in tipos_entrada:

        A = gerar_reversao_bit(
            n
        )

        salvar_entrada(
            f"reversao_bit_{n}.csv",
            A
        )



print(
    "Entradas geradas com sucesso."
)

# Exibe o caminho a partir da pasta raiz do projeto.
caminho_exibicao = (
    Path(diretorio_projeto.name) /
    diretorio_entradas.relative_to(
        diretorio_projeto
    )
)

print(
    "Arquivos salvos em:",
    caminho_exibicao
)

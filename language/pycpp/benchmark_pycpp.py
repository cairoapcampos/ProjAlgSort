import csv
import json
import sys
import time
from pathlib import Path

import sorting_algorithms_binding as modulo_algoritmos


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


diretorio_entradas = (
    diretorio_rodada /
    "input"
)


diretorio_resultados = (
    diretorio_rodada /
    "results" /
    "benchmarks"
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


quantidade_execucoes = configuracao[
    "quantidade_execucoes"
]


algoritmos_configurados = configuracao[
    "algoritmos"
]


algoritmos = []


for algoritmo_configurado in algoritmos_configurados:

    identificador = algoritmo_configurado[
        "id"
    ]


    nome_algoritmo = algoritmo_configurado[
        "nome"
    ]


    nome_funcao = (
        identificador +
        "_sort"
    )


    if not hasattr(
        modulo_algoritmos,
        nome_funcao
    ):

        raise RuntimeError(
            "Algoritmo não disponível no módulo PyCpp: "
            f"{nome_funcao}"
        )


    algoritmo = getattr(
        modulo_algoritmos,
        nome_funcao
    )


    algoritmos.append(
        (
            nome_algoritmo,
            algoritmo
        )
    )


if len(algoritmos) == 0:

    raise RuntimeError(
        "Nenhum algoritmo foi configurado para o experimento."
    )


# ============================================================
# Carregamento das entradas
# ============================================================

def carregar_entrada(nome_arquivo):

    A = []


    with open(
        nome_arquivo,
        "r"
    ) as arquivo:

        leitor = csv.reader(
            arquivo
        )


        for linha in leitor:

            A.append(
                int(
                    linha[0]
                )
            )


    return A


# ============================================================
# Execução do experimento
# ============================================================

def executar_experimento(
    algoritmo,
    A_base
):

    resultado_esperado = sorted(
        A_base
    )


    tempos = []


    # ========================================================
    # Aquecimento
    # ========================================================

    A = A_base.copy()


    A = algoritmo(
        A
    )


    if A != resultado_esperado:

        raise RuntimeError(
            "Erro na ordenação durante o aquecimento."
        )


    # ========================================================
    # Execuções cronometradas
    # ========================================================

    for execucao in range(
        1,
        quantidade_execucoes + 1
    ):

        # A cópia da lista Python não faz parte da medição.
        A = A_base.copy()


        inicio = time.perf_counter_ns()


        # A chamada inclui a passagem Python -> C++,
        # a ordenação em C++ e o retorno C++ -> Python.
        A = algoritmo(
            A
        )


        fim = time.perf_counter_ns()


        # A validação fica fora da medição.
        if A != resultado_esperado:

            raise RuntimeError(
                "O algoritmo produziu uma ordenação incorreta."
            )


        # Converte nanossegundos para milissegundos.
        tempo_ms = (
            (fim - inicio) /
            1_000_000
        )


        tempos.append(
            (
                execucao,
                tempo_ms
            )
        )


    return tempos


# ============================================================
# Benchmark
# ============================================================

def main():

    diretorio_resultados.mkdir(
        parents=True,
        exist_ok=True
    )


    arquivo_resultados = (
        diretorio_resultados /
        "benchmark_results_pycpp.csv"
    )


    with open(
        arquivo_resultados,
        "w",
        newline=""
    ) as arquivo:

        escritor = csv.writer(
            arquivo
        )


        escritor.writerow([
            "algoritmo",
            "entrada",
            "n",
            "execucao",
            "tempo_ms"
        ])


        for nome_algoritmo, algoritmo in algoritmos:

            for tipo_entrada in tipos_entrada:

                for n in tamanhos:

                    nome_arquivo = (
                        diretorio_entradas /
                        f"{tipo_entrada}_{n}.csv"
                    )


                    A_base = carregar_entrada(
                        nome_arquivo
                    )


                    if len(A_base) != n:

                        raise RuntimeError(
                            "Quantidade incorreta de elementos "
                            f"no arquivo: {nome_arquivo}"
                        )


                    print(
                        nome_algoritmo,
                        "-",
                        tipo_entrada,
                        "-",
                        n
                    )


                    tempos = executar_experimento(
                        algoritmo,
                        A_base
                    )


                    for execucao, tempo_ms in tempos:

                        escritor.writerow([
                            nome_algoritmo,
                            tipo_entrada,
                            n,
                            execucao,
                            f"{tempo_ms:.6f}"
                        ])


    print()

    print(
        "Benchmark concluído."
    )

    # Exibe o caminho a partir da pasta raiz do projeto.
    caminho_exibicao = (
        Path(diretorio_projeto.name) /
        arquivo_resultados.relative_to(
            diretorio_projeto
        )
    )

    print(
        "Resultados salvos em:",
        caminho_exibicao
    )


if __name__ == "__main__":
    main()

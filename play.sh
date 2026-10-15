#!/bin/bash

# Encerra o script imediatamente caso algum comando retorne erro.
set -e


# ============================================================
# Diretório do projeto
# ============================================================

# Obtém o diretório onde este script está localizado.
# Assim, o play.sh pode ser executado mesmo que o terminal
# não esteja atualmente na raiz do projeto.
DIRETORIO_PROJETO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Nome da pasta raiz do projeto, utilizado somente na exibição
# de caminhos para o usuário.
NOME_PROJETO="$(basename "$DIRETORIO_PROJETO")"

# Entra na raiz do projeto.
cd "$DIRETORIO_PROJETO"


# Limpar a tela
clear


echo "==============================================="
echo "ProjAlgSort - Execução completa do experimento"
echo "==============================================="


# ============================================================
# Ambiente virtual Python
# ============================================================

# Cria o ambiente virtual somente se a pasta .venv ainda
# não existir.
if [ ! -d ".venv" ]; then

    echo
    echo "Criando ambiente virtual Python..."

    python3 -m venv .venv

else

    echo
    echo "Ambiente virtual .venv já existe."

fi


# Ativa o ambiente virtual para que todos os comandos Python
# seguintes utilizem o Python e os pacotes instalados no .venv.
source .venv/bin/activate

echo
echo "Ambiente virtual ativado."


# ============================================================
# Dependências Python
# ============================================================

# Verifica as dependências definidas no requirements.txt.
# Caso alguma ainda não esteja instalada, o pip fará a
# instalação. Se já estiver instalada na versão solicitada,
# ela será mantida.
echo
echo "Verificando dependências Python..."

python -m pip install \
    --quiet \
    --disable-pip-version-check \
    -r requirements.txt

echo
echo "Dependências Python já instaladas:"
echo

python - <<'PY'
from importlib.metadata import version

pacotes = [
    "pandas",
    "matplotlib",
    "nanobind"
]

for pacote in pacotes:
    print(
        f"{pacote}: {version(pacote)}"
    )
PY


# ============================================================
# Criar nova rodada
# ============================================================

DIRETORIO_ROUNDS="rounds"

mkdir -p "$DIRETORIO_ROUNDS"


# Descobre o próximo número de rodada.
PROXIMA_RODADA=1


for DIRETORIO_RODADA_EXISTENTE in "$DIRETORIO_ROUNDS"/round_*; do

    if [ ! -d "$DIRETORIO_RODADA_EXISTENTE" ]; then
        continue
    fi


    NOME_RODADA_EXISTENTE="$(
        basename "$DIRETORIO_RODADA_EXISTENTE"
    )"


    NUMERO_RODADA="${NOME_RODADA_EXISTENTE#round_}"


    if [[ "$NUMERO_RODADA" =~ ^[0-9]+$ ]]; then

        NUMERO_RODADA=$((10#$NUMERO_RODADA))


        if [ "$NUMERO_RODADA" -ge "$PROXIMA_RODADA" ]; then

            PROXIMA_RODADA=$((NUMERO_RODADA + 1))

        fi

    fi

done


printf -v NOME_RODADA \
    "round_%03d" \
    "$PROXIMA_RODADA"


DIRETORIO_RODADA="$DIRETORIO_ROUNDS/$NOME_RODADA"


# Cria a estrutura básica da rodada.
mkdir -p \
    "$DIRETORIO_RODADA/config" \
    "$DIRETORIO_RODADA/input" \
    "$DIRETORIO_RODADA/results/benchmarks" \
    "$DIRETORIO_RODADA/results/summaries" \
    "$DIRETORIO_RODADA/tables" \
    "$DIRETORIO_RODADA/graphs"


# Copia a configuração existente no início da execução apenas
# para documentação da rodada. Os scripts continuam utilizando
# config/config.json como configuração operacional.
cp \
    config/config.json \
    "$DIRETORIO_RODADA/config/config.json"


echo
echo "============================================"
echo "Rodada criada"
echo "============================================"
echo
echo "Rodada: $NOME_RODADA"
echo "Diretório: $NOME_PROJETO/$DIRETORIO_RODADA"
echo


# ============================================================
# Gerar entradas
# ============================================================

echo
echo "============================================"
echo "Gerando entradas"
echo "============================================"
echo

python scripts/input/generate_inputs.py "$DIRETORIO_RODADA"

echo
ls -1 "$DIRETORIO_RODADA/input" | grep csv
echo

# ============================================================
# Python
# ============================================================

IMPLEMENTACAO="python"

echo
echo "============================================"
echo "Executando experimento em Python"
echo "============================================"

echo
echo "Iniciando benchmark"
echo


# Executa os benchmarks em Python puro.
python language/python/benchmark_python.py "$DIRETORIO_RODADA"

echo
echo "Iniciando cálculos de média e de desvio padrão"
echo

# Calcula média e desvio padrão dos resultados.
python scripts/statistics/calculate_statistics.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera as tabelas de comparação entre algoritmos em Python.
python scripts/tables/generate_algorithm_comparison_tables.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera os gráficos de comparação entre algoritmos em Python.
python scripts/graphs/generate_algorithm_comparison_graphs.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera as tabelas comparativas entre os tipos de entrada em Python.
python scripts/tables/generate_input_comparison_tables.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera os gráficos comparativos entre os tipos de entrada em Python.
python scripts/graphs/generate_input_comparison_graphs.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"


# ============================================================
# C++
# ============================================================

IMPLEMENTACAO="cpp"

echo
echo "============================================"
echo "Executando experimento em C++"
echo "============================================"

# Compila o benchmark C++ em modo Release: C++17, -O3 e -DNDEBUG.
g++ -std=c++17 -O3 -DNDEBUG \
    language/cpp/benchmark_cpp.cpp \
    language/cpp/sorting_algorithms.cpp \
    -o language/cpp/benchmark_cpp

echo
echo "Iniciando benchmark"
echo


# Executa o benchmark em C++ puro.
./language/cpp/benchmark_cpp "$DIRETORIO_RODADA"

echo
echo "Iniciando cálculos de média e de desvio padrão"
echo

# Calcula média e desvio padrão dos resultados.
python scripts/statistics/calculate_statistics.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera as tabelas de comparação entre algoritmos em C++.
python scripts/tables/generate_algorithm_comparison_tables.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera os gráficos de comparação entre algoritmos em C++.
python scripts/graphs/generate_algorithm_comparison_graphs.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera as tabelas comparativas entre os tipos de entrada em C++.
python scripts/tables/generate_input_comparison_tables.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera os gráficos comparativos entre os tipos de entrada em C++.
python scripts/graphs/generate_input_comparison_graphs.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"


# ============================================================
# PyCpp
# ============================================================

IMPLEMENTACAO="pycpp"

echo
echo "============================================"
echo "Executando experimento PyCpp"
echo "============================================"

# Remove a pasta de compilação anterior, caso exista.
rm -rf language/pycpp/build

# Remove um módulo compilado anteriormente, caso exista.
rm -f language/pycpp/sorting_algorithms_binding*.so

echo
echo "Configurando o CMake"
echo

# Configura o projeto CMake.
# O Python e o nanobind utilizados são os pertencentes
# ao ambiente virtual atualmente ativado.
# Usa o mesmo g++ do benchmark C++ puro. Com GCC,
# CMAKE_BUILD_TYPE=Release aplica -O3 e -DNDEBUG.
cmake \
    -S language/pycpp \
    -B language/pycpp/build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_CXX_COMPILER="$(command -v g++)" \
    -DPython_EXECUTABLE="$(which python)" \
    -Dnanobind_DIR="$(python -m nanobind --cmake_dir)"

echo
echo "Fazendo a compilação da biblioteca"
echo

# Compila o módulo C++ utilizando todos os núcleos disponíveis.
cmake --build language/pycpp/build -j"$(nproc)"

# Simplifica o nome do módulo gerado pelo Python.
mv language/pycpp/sorting_algorithms_binding*.so \
   language/pycpp/sorting_algorithms_binding.so

echo
echo "Iniciando benchmark"
echo


# Executa o benchmark Python utilizando a biblioteca C++.
python language/pycpp/benchmark_pycpp.py "$DIRETORIO_RODADA"

echo
echo "Iniciando cálculos de média e de desvio padrão"
echo

# Calcula média e desvio padrão dos resultados.
python scripts/statistics/calculate_statistics.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera as tabelas de comparação entre algoritmos em PyCpp.
python scripts/tables/generate_algorithm_comparison_tables.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera os gráficos de comparação entre algoritmos em PyCpp.
python scripts/graphs/generate_algorithm_comparison_graphs.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera as tabelas comparativas entre os tipos de entrada em PyCpp.
python scripts/tables/generate_input_comparison_tables.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"

echo

# Gera os gráficos comparativos entre os tipos de entrada em PyCpp.
python scripts/graphs/generate_input_comparison_graphs.py "$IMPLEMENTACAO" "$DIRETORIO_RODADA"


# ============================================================
# Comparação entre Python, PyCpp e Cpp
# ============================================================

echo
echo "============================================"
echo "Gerando comparações"
echo "============================================"
echo

# Gera as tabelas de comparação entre Python, PyCpp e Cpp.
python scripts/tables/generate_implementation_comparison_tables.py "$DIRETORIO_RODADA"

echo

# Gera os gráficos de comparação entre Python, PyCpp e Cpp.
python scripts/graphs/generate_implementation_comparison_graphs.py "$DIRETORIO_RODADA"


# ============================================================
# Finalização
# ============================================================

echo
echo "============================================"
echo "Experimento concluído com sucesso."
echo "Rodada: $NOME_RODADA"
echo "============================================"

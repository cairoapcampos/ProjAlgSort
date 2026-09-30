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
# Gerar entradas
# ============================================================

echo
echo "============================================"
echo "Gerando entradas"
echo "============================================"
echo

python input/generate_inputs.py

echo
ls -1 input | grep csv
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
python language/python/benchmark_python.py

echo
echo "Iniciando cálculos de média e de desvio padrão"
echo

# Calcula média e desvio padrão dos resultados.
python analysis/statistics/calculate_statistics.py "$IMPLEMENTACAO"

echo

# Gera as tabelas da implementação Python.
python analysis/tables/generate_tables.py "$IMPLEMENTACAO"

echo

# Gera os gráficos da implementação Python.
python analysis/graphs/generate_graphs.py "$IMPLEMENTACAO"


# ============================================================
# C++
# ============================================================

IMPLEMENTACAO="cpp"

echo
echo "============================================"
echo "Executando experimento em C++"
echo "============================================"

# Compila o benchmark C++ utilizando C++17 e otimização -O3.
g++ -std=c++17 -O3 \
    language/cpp/benchmark_cpp.cpp \
    language/cpp/sorting_algorithms.cpp \
    -o language/cpp/benchmark_cpp

echo
echo "Iniciando benchmark"
echo


# Executa o benchmark em C++ puro.
./language/cpp/benchmark_cpp

echo
echo "Iniciando cálculos de média e de desvio padrão"
echo

# Calcula média e desvio padrão dos resultados.
python analysis/statistics/calculate_statistics.py "$IMPLEMENTACAO"

echo

# Gera as tabelas da implementação C++.
python analysis/tables/generate_tables.py "$IMPLEMENTACAO"

echo

# Gera os gráficos da implementação C++.
python analysis/graphs/generate_graphs.py "$IMPLEMENTACAO"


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
cmake \
    -S language/pycpp \
    -B language/pycpp/build \
    -DCMAKE_BUILD_TYPE=Release \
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
python language/pycpp/benchmark_pycpp.py

echo
echo "Iniciando cálculos de média e de desvio padrão"
echo

# Calcula média e desvio padrão dos resultados.
python analysis/statistics/calculate_statistics.py "$IMPLEMENTACAO"

echo

# Gera as tabelas da implementação PyCpp.
python analysis/tables/generate_tables.py "$IMPLEMENTACAO"

echo

# Gera os gráficos da implementação PyCpp.
python analysis/graphs/generate_graphs.py "$IMPLEMENTACAO"


# ============================================================
# Comparação entre Python, PyCpp e Cpp
# ============================================================

echo
echo "============================================"
echo "Gerando comparações"
echo "============================================"
echo

# Gera as tabelas comparativas das três implementações.
python analysis/tables/generate_comparison_tables.py

echo

# Gera os gráficos comparativos das três implementações.
python analysis/graphs/generate_comparison_graphs.py


# ============================================================
# Finalização
# ============================================================

echo
echo "============================================"
echo "Experimento concluído com sucesso."
echo "============================================"

# Resumo de comandos

Obs: Ordem recomendada para executar todo o experimento. Para o passo a passo explicado, veja o [guia de execução](guide.md).

## Configuração do experimento

```text
config/config.json
```

A seleção dos algoritmos executados também é feita nesse arquivo. Os comandos abaixo permanecem os mesmos independentemente de serem selecionados um, dois ou os três algoritmos disponíveis.

Configuração atual: tamanhos `1024`, `4096`, `16384` e `32768`; entradas `crescente`, `decrescente`, `aleatoria` e `reversao_bit` (Reversão de Bit).


## Diretório da rodada

Os comandos manuais abaixo usam `rounds/round_001` como exemplo.

Na execução normal do projeto, recomenda-se utilizar:

```bash
./play.sh
```

O `play.sh` cria automaticamente a próxima rodada disponível (`round_001`, `round_002`, ...), prepara suas subpastas e executa todas as etapas.

Para executar as etapas manualmente, primeiro crie a estrutura da rodada:

```bash
mkdir -p \
    rounds/round_001/config \
    rounds/round_001/input \
    rounds/round_001/results/benchmarks \
    rounds/round_001/results/summaries \
    rounds/round_001/tables \
    rounds/round_001/graphs
```

Depois copie a configuração utilizada para a pasta da rodada:

```bash
cp config/config.json rounds/round_001/config/config.json
```


## Acessar ambiente virtual Python

Caso o ambiente virtual `.venv` ainda não tenha sido criado em uma execução anterior, execute:

```bash
python3 -m venv .venv
```

Depois ative o ambiente:

```bash
source .venv/bin/activate
```

Caso não tenha instalado as bibliotecas utilizadas em uma execução anterior, execute:

```bash
python -m pip install -r requirements.txt
```


## Gerar entradas

As entradas são geradas de acordo com `config/config.json`.

```bash
python scripts/input/generate_inputs.py rounds/round_001
```


## Python


```bash
python language/python/benchmark_python.py rounds/round_001
```

```bash
python scripts/statistics/calculate_statistics.py python rounds/round_001
```

```bash
python scripts/tables/generate_algorithm_comparison_tables.py python rounds/round_001
```

```bash
python scripts/graphs/generate_algorithm_comparison_graphs.py python rounds/round_001
```

```bash
python scripts/tables/generate_input_comparison_tables.py python rounds/round_001
```

```bash
python scripts/graphs/generate_input_comparison_graphs.py python rounds/round_001
```


## C++


```bash
g++ -std=c++17 -O3 -DNDEBUG \
    language/cpp/benchmark_cpp.cpp \
    language/cpp/sorting_algorithms.cpp \
    -o language/cpp/benchmark_cpp
```

```bash
./language/cpp/benchmark_cpp rounds/round_001
```

```bash
python scripts/statistics/calculate_statistics.py cpp rounds/round_001
```

```bash
python scripts/tables/generate_algorithm_comparison_tables.py cpp rounds/round_001
```

```bash
python scripts/graphs/generate_algorithm_comparison_graphs.py cpp rounds/round_001
```

```bash
python scripts/tables/generate_input_comparison_tables.py cpp rounds/round_001
```

```bash
python scripts/graphs/generate_input_comparison_graphs.py cpp rounds/round_001
```


## PyCpp


```bash
rm -rf language/pycpp/build
```

```bash
rm -f language/pycpp/sorting_algorithms_binding*.so
```

```bash
cmake \
    -S language/pycpp \
    -B language/pycpp/build \
    -DCMAKE_BUILD_TYPE=Release \
    -DPython_EXECUTABLE="$(which python)" \
    -Dnanobind_DIR="$(python -m nanobind --cmake_dir)"
```

```bash
cmake --build language/pycpp/build -j$(nproc)
```

```bash
mv language/pycpp/sorting_algorithms_binding*.so \
   language/pycpp/sorting_algorithms_binding.so
```

```bash
python language/pycpp/benchmark_pycpp.py rounds/round_001
```

```bash
python scripts/statistics/calculate_statistics.py pycpp rounds/round_001
```

```bash
python scripts/tables/generate_algorithm_comparison_tables.py pycpp rounds/round_001
```

```bash
python scripts/graphs/generate_algorithm_comparison_graphs.py pycpp rounds/round_001
```

```bash
python scripts/tables/generate_input_comparison_tables.py pycpp rounds/round_001
```

```bash
python scripts/graphs/generate_input_comparison_graphs.py pycpp rounds/round_001
```


## Comparação entre Python, PyCpp e Cpp


```bash
python scripts/tables/generate_implementation_comparison_tables.py rounds/round_001
```

```bash
python scripts/graphs/generate_implementation_comparison_graphs.py rounds/round_001
```

## Finalizar o ambiente virtual

```bash
deactivate
```

Obs: Os comandos deste resumo podem ser executados pelo script `play.sh`. Veja a seção ["Como executar"](../README.md#3-como-executar) no README principal do projeto.

Para orientações sobre como adicionar novos algoritmos ou uma nova linguagem/forma de implementação, veja o [guia de extensão](extending.md).

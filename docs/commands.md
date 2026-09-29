# Resumo de comandos

Obs: Ordem recomendada para executar todo o experimento. Para o passo a passo explicado, veja o [guia de execução](guide.md).

## Configuração do experimento

```text
config/config.json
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
python input/generate_inputs.py
```


## Python


```bash
python language/python/benchmark_python.py
```

```bash
python analysis/statistics/calculate_statistics_python.py
```

```bash
python analysis/tables/generate_tables_python.py
```

```bash
python analysis/graphs/generate_graphs_python.py
```


## C++


```bash
g++ -std=c++17 -O3 \
    language/cpp/benchmark_cpp.cpp \
    language/cpp/sorting_algorithms.cpp \
    -o language/cpp/benchmark_cpp
```

```bash
./language/cpp/benchmark_cpp
```

```bash
python analysis/statistics/calculate_statistics_cpp.py
```

```bash
python analysis/tables/generate_tables_cpp.py
```

```bash
python analysis/graphs/generate_graphs_cpp.py
```


## PyCpp


```bash
rm -rf language/pycpp/build
```

```bash
rm -f language/pycpp/sorting_algorithms*.so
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
mv language/pycpp/sorting_algorithms*.so \
   language/pycpp/sorting_algorithms.so
```

```bash
python language/pycpp/benchmark_pycpp.py
```

```bash
python analysis/statistics/calculate_statistics_pycpp.py
```

```bash
python analysis/tables/generate_tables_pycpp.py
```

```bash
python analysis/graphs/generate_graphs_pycpp.py
```


## Comparação entre Python, Cpp e PyCpp


```bash
python analysis/tables/generate_comparison_tables.py
```

```bash
python analysis/graphs/generate_comparison_graphs.py
```

## Finalizar o ambiente virtual

```bash
deactivate
```

Obs: Os comandos deste resumo podem ser executados pelo script `play.sh`. Veja a seção ["Como executar"](../README.md#3-como-executar) no README principal do projeto.

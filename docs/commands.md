# Resumo de comandos

Obs: Ordem recomendada para executar todo o experimento. Para o passo a passo explicado, veja o [guia de execução](guide.md).

## Configuração do experimento

```text
config/config.json
```

A seleção dos algoritmos executados também é feita nesse arquivo. Os comandos abaixo permanecem os mesmos independentemente de serem selecionados um, dois ou os três algoritmos disponíveis.

Configuração atual: tamanhos `1024`, `4096`, `16384` e `32768`; entradas `crescente`, `decrescente`, `aleatoria` e `bit_reversal`.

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
python analysis/statistics/calculate_statistics.py python
```

```bash
python analysis/tables/generate_tables.py python
```

```bash
python analysis/graphs/generate_graphs.py python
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
python analysis/statistics/calculate_statistics.py cpp
```

```bash
python analysis/tables/generate_tables.py cpp
```

```bash
python analysis/graphs/generate_graphs.py cpp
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
python language/pycpp/benchmark_pycpp.py
```

```bash
python analysis/statistics/calculate_statistics.py pycpp
```

```bash
python analysis/tables/generate_tables.py pycpp
```

```bash
python analysis/graphs/generate_graphs.py pycpp
```


## Comparação entre Python, PyCpp e Cpp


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

Para orientações sobre como adicionar novos algoritmos ou uma nova linguagem/forma de implementação, veja o [guia de extensão](extending.md).

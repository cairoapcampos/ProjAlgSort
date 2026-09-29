# Guia de execução

## 1. Requisitos

O projeto foi desenvolvido para Linux.

É necessário possuir:

```text
Python 3
python3-venv
g++
CMake
nlohmann-json3-dev
```

No Ubuntu, Linux Mint e distribuições derivadas:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip nlohmann-json3-dev g++ cmake
```

O pacote `nlohmann-json3-dev` é utilizado pelo benchmark em C++ para ler o arquivo `config/config.json`.

---

## 2. Criar o ambiente virtual

Todos os comandos deste guia devem ser executados a partir da raiz do projeto:

```text
ProjAlgSort/
```

Crie o ambiente virtual:

```bash
python3 -m venv .venv
```

Ative-o:

```bash
source .venv/bin/activate
```

Confirme qual Python está sendo utilizado:

```bash
which python
python --version
```

O caminho mostrado por `which python` deve apontar para:

```text
ProjAlgSort/.venv/bin/python
```

---

## 3. Instalar as dependências Python

Com o ambiente virtual ativado:

```bash
python -m pip install --upgrade pip
```

Instale:

```bash
python -m pip install -r requirements.txt
```

Para verificar o nanobind:

```bash
python -m nanobind --version
```

Para localizar seus arquivos do CMake:

```bash
python -m nanobind --cmake_dir
```

---

## 3.1 Configuração do experimento

Os principais parâmetros do experimento são definidos em:

```text
config/config.json
```

Exemplo:

```json
{
    "tamanhos": [
        100,
        1000,
        10000,
        100000,
        1000000
    ],
    "tipos_entrada": [
        "crescente",
        "decrescente",
        "aleatoria"
    ],
    "quantidade_execucoes": 15,
    "semente_aleatoria": 42
}
```

Os campos possuem as seguintes funções:

- `tamanhos`: define os tamanhos das entradas utilizadas nos experimentos;
- `tipos_entrada`: define os tipos de entrada que serão gerados e utilizados;
- `quantidade_execucoes`: define a quantidade de execuções cronometradas de cada caso;
- `semente_aleatoria`: define a semente utilizada na geração das entradas aleatórias.

O mesmo arquivo é utilizado por:

```text
input/generate_inputs.py
language/python/benchmark_python.py
language/cpp/benchmark_cpp.cpp
language/pycpp/benchmark_pycpp.py
```

Dessa forma, os principais parâmetros do experimento podem ser alterados em um único local.

---

## 4. Gerar as entradas

As entradas são geradas de acordo com os parâmetros definidos em:

```text
config/config.json
```

Para gerar os arquivos:

```bash
python input/generate_inputs.py
```

Os arquivos serão armazenados em:

```text
input/
```

Para cada tamanho configurado, são geradas as entradas indicadas em `tipos_entrada`.

As entradas aleatórias utilizam a semente definida em `semente_aleatoria`.

As mesmas entradas devem ser reutilizadas pelas versões Python, Cpp e PyCpp.

---

# 5. Experimento em Python

## 5.1 Executar o benchmark

```bash
python language/python/benchmark_python.py
```

O arquivo gerado será:

```text
results/benchmarks/benchmark_results_python.csv
```

---

## 5.2 Calcular média e desvio padrão

```bash
python analysis/statistics/calculate_statistics_python.py
```

Será gerado:

```text
results/summaries/summary_python.csv
```

---

## 5.3 Gerar as tabelas

```bash
python analysis/tables/generate_tables_python.py
```

As tabelas serão armazenadas em:

```text
tables/python/
```

---

## 5.4 Gerar os gráficos

```bash
python analysis/graphs/generate_graphs_python.py
```

Os gráficos serão armazenados em:

```text
graphs/python/
```

---

# 6. Experimento em C++

## 6.1 Compilar

A versão C++ utiliza o padrão C++17 e otimização `-O3`.

O benchmark em C++ utiliza `nlohmann/json` para ler `config/config.json`. Essa leitura ocorre antes das medições e não faz parte do tempo cronometrado dos algoritmos.

```bash
g++ -std=c++17 -O3 \
    language/cpp/benchmark_cpp.cpp \
    language/cpp/sorting_algorithms.cpp \
    -o language/cpp/benchmark_cpp
```

Não é utilizado `-march=native`, mantendo maior portabilidade entre máquinas.

---

## 6.2 Executar o benchmark

```bash
./language/cpp/benchmark_cpp
```

Será gerado:

```text
results/benchmarks/benchmark_results_cpp.csv
```

---

## 6.3 Calcular média e desvio padrão

```bash
python analysis/statistics/calculate_statistics_cpp.py
```

Será gerado:

```text
results/summaries/summary_cpp.csv
```

---

## 6.4 Gerar as tabelas

```bash
python analysis/tables/generate_tables_cpp.py
```

As tabelas serão armazenadas em:

```text
tables/cpp/
```

---

## 6.5 Gerar os gráficos

```bash
python analysis/graphs/generate_graphs_cpp.py
```

Os gráficos serão armazenados em:

```text
graphs/cpp/
```

---

# 7. Experimento Python com C++ e nanobind

A versão PyCpp utiliza as mesmas implementações presentes em:

```text
language/cpp/sorting_algorithms.cpp
language/cpp/sorting_algorithms.hpp
```

O arquivo:

```text
language/pycpp/bindings.cpp
```

é responsável por disponibilizar os algoritmos para o Python através do nanobind.

O módulo Python recebe o nome:

```text
sorting_algorithms
```

---

## 7.1 Limpar uma compilação anterior

Antes de recompilar:

```bash
rm -rf language/pycpp/build
```

Caso exista uma biblioteca antiga:

```bash
rm -f language/pycpp/sorting_algorithms*.so
```

---

## 7.2 Configurar o projeto com CMake

Com o ambiente virtual ativado:

```bash
cmake \
    -S language/pycpp \
    -B language/pycpp/build \
    -DCMAKE_BUILD_TYPE=Release \
    -DPython_EXECUTABLE="$(which python)" \
    -Dnanobind_DIR="$(python -m nanobind --cmake_dir)"
```

O CMake deve encontrar o Python pertencente ao ambiente virtual.

---

## 7.3 Compilar a biblioteca

```bash
cmake --build language/pycpp/build -j$(nproc)
```

Ao final, será gerado um módulo semelhante a:

```text
sorting_algorithms.cpython-310-x86_64-linux-gnu.so
```

O nome pode variar conforme a versão do Python e a arquitetura.

Caso seja desejado um nome mais simples, ele pode ser renomeado para:

```text
sorting_algorithms.so
```

Use:

```bash
mv language/pycpp/sorting_algorithms*.so \
   language/pycpp/sorting_algorithms.so
```

Esse comando deve ser executado após a compilação e depois da remoção de bibliotecas antigas, conforme indicado anteriormente.

O módulo deve ter sido definido no C++ como:

```cpp
NB_MODULE(sorting_algorithms, m)
```

---

## 7.4 Executar o benchmark PyCpp

```bash
python language/pycpp/benchmark_pycpp.py
```

Será gerado:

```text
results/benchmarks/benchmark_results_pycpp.csv
```

---

## 7.5 Calcular média e desvio padrão

```bash
python analysis/statistics/calculate_statistics_pycpp.py
```

Será gerado:

```text
results/summaries/summary_pycpp.csv
```

---

## 7.6 Gerar as tabelas

```bash
python analysis/tables/generate_tables_pycpp.py
```

As tabelas serão armazenadas em:

```text
tables/pycpp/
```

---

## 7.7 Gerar os gráficos

```bash
python analysis/graphs/generate_graphs_pycpp.py
```

Os gráficos serão armazenados em:

```text
graphs/pycpp/
```

---

## 7.8 Gerar as tabelas comparativas entre Python, Cpp e PyCpp

Depois que os três arquivos de resumo tiverem sido gerados:

```text
results/summaries/summary_python.csv
results/summaries/summary_cpp.csv
results/summaries/summary_pycpp.csv
```

execute:

```bash
python analysis/tables/generate_comparison_tables.py
```

O script compara diretamente as três formas de implementação:

```text
Python
Cpp
PyCpp
```

Para cada algoritmo e tipo de entrada, é gerada uma tabela contendo:

- tamanho da entrada;
- tempo médio de execução;
- desvio padrão.

São considerados:

```text
Radix Sort
Heap Sort
Shell Sort
```

e:

```text
crescente
decrescente
aleatoria
```

Assim, são geradas 9 tabelas comparativas na pasta:

```text
tables/comparison/
```

com nomes no padrão:

```text
comparison_table_radix_sort_crescente.png
comparison_table_heap_sort_aleatoria.png
comparison_table_shell_sort_decrescente.png
```

Essas tabelas permitem comparar diretamente os resultados de Python puro, C++ puro e Python utilizando a biblioteca C++ por meio do nanobind.

---

## 7.9 Gerar os gráficos comparativos entre Python, Cpp e PyCpp

Depois que os três arquivos de resumo tiverem sido gerados:

```text
results/summaries/summary_python.csv
results/summaries/summary_cpp.csv
results/summaries/summary_pycpp.csv
```

execute:

```bash
python analysis/graphs/generate_comparison_graphs.py
```

O script compara diretamente as três formas de implementação:

```text
Python
Cpp
PyCpp
```

Para cada algoritmo e tipo de entrada, é gerada uma figura com quatro gráficos:

- gráfico de linhas em escala normal;
- gráfico de linhas em escala logarítmica;
- gráfico de barras em escala normal;
- gráfico de barras em escala logarítmica.

São considerados:

```text
Radix Sort
Heap Sort
Shell Sort
```

e:

```text
crescente
decrescente
aleatoria
```

Assim, são geradas 9 figuras comparativas na pasta:

```text
graphs/comparison/
```

com nomes no padrão:

```text
comparison_implementations_radix_sort_crescente.png
comparison_implementations_heap_sort_aleatoria.png
comparison_implementations_shell_sort_decrescente.png
```

Esses gráficos permitem comparar diretamente o desempenho de Python puro, C++ puro e Python utilizando a biblioteca C++ por meio do nanobind.

---

# 8. Arquivos de resultados

Após executar os três experimentos, a pasta `results/` deverá conter:

```text
results/
├── benchmarks/
│   ├── benchmark_results_python.csv
│   ├── benchmark_results_cpp.csv
│   └── benchmark_results_pycpp.csv
│
└── summaries/
    ├── summary_python.csv
    ├── summary_cpp.csv
    └── summary_pycpp.csv
```

A pasta `benchmarks/` contém as medições individuais de cada execução.

Os arquivos `benchmark_results_*.csv` possuem:

```text
algoritmo,entrada,n,execucao,tempo_ms
```

Exemplo:

```csv
Radix Sort,crescente,100,1,0.123456
```

A pasta `summaries/` contém os resultados estatísticos calculados a partir dos benchmarks.

Os arquivos `summary_*.csv` possuem:

```text
algoritmo
entrada
n
media_ms
desvio_padrao_ms
```

---

Para o resumo com todos os comandos em ordem, sem as explicações, veja o [resumo de comandos](commands.md).

<p align="center">
  <img src="docs/img_proj_pt.png" alt="ProjAlgSort - Algoritmos de Ordenação em Python, C++ e PyCpp" width="100%">
</p>

# ProjAlgSort (Algoritmos de Ordenação em Python, C++ e Python com C++)

## 1. Objetivo

Este projeto compara o desempenho de três algoritmos de ordenação:

- Radix Sort
- Heap Sort
- Shell Sort

Os algoritmos são avaliados em três formas de implementação:

- **Python** — implementação em Python puro;
- **Cpp** — implementação em C++ puro;
- **PyCpp** — Python utilizando uma biblioteca C++ por meio de bindings com **nanobind**.

O objetivo é observar:

1. o comportamento dos algoritmos para diferentes tamanhos e tipos de entrada;
2. a diferença de desempenho entre Python e C++;
3. o ganho obtido ao utilizar algoritmos implementados em C++ dentro de programas Python por meio de bindings.

---

## 2. Estrutura do projeto

```text
ProjAlgSort/
├── .venv/
│
├── config/
│   └── config.json
│
├── docs/
│   ├── img_proj_en.png
│   ├── img_proj_pt.png
│   ├── methodology.md
│   ├── guide.md
│   └── commands.md
│
├── input/
│   ├── generate_inputs.py
│   └── *.csv
│
├── language/
│   ├── python/
│   │   ├── sorting_algorithms.py
│   │   └── benchmark_python.py
│   │
│   ├── cpp/
│   │   ├── sorting_algorithms.hpp
│   │   ├── sorting_algorithms.cpp
│   │   ├── benchmark_cpp.cpp
│   │   └── benchmark_cpp
│   │
│   └── pycpp/
│       ├── bindings.cpp
│       ├── CMakeLists.txt
│       ├── benchmark_pycpp.py
│       └── sorting_algorithms.so
│
├── analysis/
│   ├── statistics/
│   │   ├── calculate_statistics_python.py
│   │   ├── calculate_statistics_cpp.py
│   │   └── calculate_statistics_pycpp.py
│   │
│   ├── tables/
│   │   ├── generate_tables_python.py
│   │   ├── generate_tables_cpp.py
│   │   ├── generate_tables_pycpp.py
│   │   └── generate_comparison_tables.py
│   │
│   └── graphs/
│       ├── generate_graphs_python.py
│       ├── generate_graphs_cpp.py
│       ├── generate_graphs_pycpp.py
│       └── generate_comparison_graphs.py
│
├── results/
│   ├── benchmarks/
│   │   ├── benchmark_results_python.csv
│   │   ├── benchmark_results_cpp.csv
│   │   └── benchmark_results_pycpp.csv
│   │
│   └── summaries/
│       ├── summary_python.csv
│       ├── summary_cpp.csv
│       └── summary_pycpp.csv
│
├── graphs/
│   ├── python/
│   │   └── comparison_python_*.png
│   ├── cpp/
│   │   └── comparison_cpp_*.png
│   ├── pycpp/
│   │   └── comparison_pycpp_*.png
│   └── comparison/
│       └── comparison_implementations_*.png
│
│   # Organização dos gráficos:
│   # python/     → gráficos dos algoritmos em Python puro
│   # cpp/        → gráficos dos algoritmos em C++ puro
│   # pycpp/      → gráficos dos algoritmos via nanobind
│   # comparison/ → comparação Python × Cpp × PyCpp
│
├── tables/
│   ├── python/
│   │   └── table_python_*.png
│   ├── cpp/
│   │   └── table_cpp_*.png
│   ├── pycpp/
│   │   └── table_pycpp_*.png
│   └── comparison/
│       └── comparison_table_*.png
│
├── play.sh
└── README.md
```

---

## 2.1 Organização dos scripts de análise

Os scripts da pasta `analysis/` são separados por função:

```text
analysis/statistics/ → cálculo de média e desvio padrão
analysis/tables/     → geração das tabelas individuais e comparativas
analysis/graphs/     → geração dos gráficos individuais e comparativos
```

---

## 3. Como executar

Os principais parâmetros do experimento são definidos em:

```text
config/config.json
```

Nesse arquivo são configurados os tamanhos das entradas, os tipos de entrada, a quantidade de execuções cronometradas e a semente utilizada na geração das entradas aleatórias.

O ambiente virtual, a instalação de dependências e a execução completa do experimento (Python, C++ e PyCpp, incluindo estatísticas, tabelas e gráficos) podem ser feitos automaticamente com:

```bash
chmod +x play.sh
./play.sh
```

Para instruções detalhadas de cada etapa (requisitos, criação do `.venv`, compilação do C++, build do módulo PyCpp com CMake/nanobind, comandos individuais e arquivos gerados), veja o [guia de execução](docs/guide.md).

---

## 4. Documentação adicional

- [Metodologia e ambiente de testes](docs/methodology.md) — configuração do experimento, tipos e tamanhos de entrada, metodologia dos benchmarks, hardware e software utilizados, e observações sobre reprodutibilidade.
- [Guia de execução](docs/guide.md) — requisitos, passo a passo de cada experimento (Python, C++, PyCpp) e arquivos de resultado gerados.
- [Resumo de comandos](docs/commands.md) — cheatsheet com todos os comandos, sem explicações, na ordem recomendada de execução.

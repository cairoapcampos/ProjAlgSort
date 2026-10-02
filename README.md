<p align="center">
  <img src="docs/img_proj_pt.png" alt="ProjAlgSort - Algoritmos de Ordenação em Python, C++ e PyCpp" width="100%">
</p>

# ProjAlgSort (Algoritmos de Ordenação em Python, C++ e Python com C++)

## 1. Objetivo

Este projeto disponibiliza atualmente três algoritmos de ordenação para os experimentos:

- Radix Sort
- Heap Sort
- Shell Sort

Os algoritmos que participam de cada execução são definidos em `config/config.json`. Dessa forma, é possível executar um, dois ou os três algoritmos disponíveis sem alterar os scripts de benchmark.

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
├── requirements.txt
│
├── config/
│   └── config.json
│
├── docs/
│   ├── img_proj_en.png
│   ├── img_proj_pt.png
│   ├── methodology.md
│   ├── guide.md
│   ├── extending.md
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
│       └── sorting_algorithms_binding.so
│
├── analysis/
│   ├── statistics/
│   │   └── calculate_statistics.py
│   │
│   ├── tables/
│   │   ├── generate_tables.py
│   │   └── generate_comparison_tables.py
│   │
│   └── graphs/
│       ├── generate_graphs.py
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
│   │   ├── comparison_python_normal.png
│   │   └── comparison_python_log.png
│   ├── cpp/
│   │   ├── comparison_cpp_normal.png
│   │   └── comparison_cpp_log.png
│   ├── pycpp/
│   │   ├── comparison_pycpp_normal.png
│   │   └── comparison_pycpp_log.png
│   └── comparison/
│       ├── radix_sort/
│       │   ├── comparison_implementations_radix_sort_normal.png
│       │   └── comparison_implementations_radix_sort_log.png
│       ├── heap_sort/
│       │   ├── comparison_implementations_heap_sort_normal.png
│       │   └── comparison_implementations_heap_sort_log.png
│       └── shell_sort/
│           ├── comparison_implementations_shell_sort_normal.png
│           └── comparison_implementations_shell_sort_log.png
│
│   # Organização dos gráficos:
│   # python/     → comparação dos algoritmos em Python puro
│   # cpp/        → comparação dos algoritmos em C++ puro
│   # pycpp/      → comparação dos algoritmos via nanobind
│   # comparison/ → comparação Python × PyCpp × Cpp, separada por algoritmo
│
├── tables/
│   ├── python/
│   │   └── table_python_*.png
│   ├── cpp/
│   │   └── table_cpp_*.png
│   ├── pycpp/
│   │   └── table_pycpp_*.png
│   └── comparison/
│       ├── radix_sort/
│       │   └── comparison_table_radix_sort_*.png
│       ├── heap_sort/
│       │   └── comparison_table_heap_sort_*.png
│       └── shell_sort/
│           └── comparison_table_shell_sort_*.png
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

Os scripts `calculate_statistics.py`, `generate_tables.py` e `generate_graphs.py` são reutilizados pelas três implementações. A implementação analisada é informada por parâmetro: `python`, `cpp` ou `pycpp`.

---

## 3. Como executar

Os principais parâmetros do experimento são definidos em:

```text
config/config.json
```

Nesse arquivo são configurados os tamanhos das entradas, os tipos de entrada, os algoritmos participantes, a quantidade de execuções cronometradas e a semente utilizada na geração das entradas aleatórias.

Na configuração atual são utilizados os tamanhos `1024`, `4096`, `16384` e `32768`, com entradas `crescente`, `decrescente`, `aleatoria` e `bit_reversal`. Como a geração `bit_reversal` utilizada pelo projeto trabalha com inversão dos bits dos índices, os tamanhos dessa configuração são potências de 2.

O ambiente virtual, a instalação de dependências e a execução completa do experimento (Python, C++ e PyCpp, incluindo estatísticas, tabelas e gráficos) podem ser feitos automaticamente com:

```bash
chmod +x play.sh
```
```bash
./play.sh
```

Para instruções detalhadas de cada etapa (requisitos, criação do `.venv`, compilação do C++, build do módulo PyCpp com CMake/nanobind, comandos individuais e arquivos gerados), veja o [guia de execução](docs/guide.md).

---

## 4. Documentação adicional

- [Metodologia e ambiente de testes](docs/methodology.md) — configuração do experimento, tipos e tamanhos de entrada, metodologia dos benchmarks, hardware e software utilizados, e observações sobre reprodutibilidade.
- [Guia de execução](docs/guide.md) — requisitos, passo a passo de cada experimento (Python, C++, PyCpp) e arquivos de resultado gerados.
- [Resumo de comandos](docs/commands.md) — cheatsheet com todos os comandos, sem explicações, na ordem recomendada de execução.
- [Guia de extensão](docs/extending.md) — orientação para adicionar novos algoritmos ou uma nova linguagem/forma de implementação mantendo a organização e a metodologia do projeto.

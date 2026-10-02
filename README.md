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
├── rounds/
│   └── round_XXX/
│       ├── config/
│       │   └── config.json
│       ├── input/
│       │   └── *.csv
│       ├── results/
│       │   ├── benchmarks/
│       │   │   └── benchmark_results_*.csv
│       │   └── summaries/
│       │       └── summary_*.csv
│       ├── tables/
│       │   ├── python/
│       │   ├── cpp/
│       │   ├── pycpp/
│       │   └── comparison/
│       └── graphs/
│           ├── python/
│           ├── cpp/
│           ├── pycpp/
│           └── comparison/
│
├── scripts/
│   ├── input/
│   │   └── generate_inputs.py
│   ├── statistics/
│   │   └── calculate_statistics.py
│   ├── tables/
│   │   ├── generate_tables.py
│   │   └── generate_comparison_tables.py
│   └── graphs/
│       ├── generate_graphs.py
│       └── generate_comparison_graphs.py
│
├── play.sh
├── README.md
└── requirements.txt
```

A pasta `rounds/` concentra as execuções do experimento. Ao iniciar o `play.sh`, é criada a próxima pasta de rodada numerada disponível, como `round_001`, `round_002` e assim por diante. Se uma etapa falhar ou a execução for interrompida, a pasta parcial permanece e ocupa esse número; uma execução posterior cria outra rodada, sem retomar ou remover a anterior.

Cada rodada mantém seus próprios arquivos de entrada, resultados, tabelas e gráficos. Também é armazenada uma cópia de `config/config.json` em `rounds/round_XXX/config/config.json` para documentar a configuração utilizada naquela execução. Os scripts continuam usando `config/config.json` como configuração operacional.

### 2.1 Organização dos scripts

Os scripts auxiliares ficam concentrados em `scripts/` e são separados por função:

```text
scripts/input/       → geração das entradas
scripts/statistics/  → cálculo de média e desvio padrão
scripts/tables/      → geração das tabelas individuais e comparativas
scripts/graphs/      → geração dos gráficos individuais e comparativos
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

O ambiente virtual, a instalação de dependências, a criação de uma nova rodada e a execução completa do experimento (Python, C++ e PyCpp, incluindo estatísticas, tabelas e gráficos) podem ser feitos automaticamente com:

```bash
chmod +x play.sh
```
```bash
./play.sh
```

Para instruções detalhadas de cada etapa (requisitos, criação do `.venv`, organização das rodadas, compilação do C++, build do módulo PyCpp com CMake/nanobind, comandos individuais e arquivos gerados), veja o [guia de execução](docs/guide.md).

---

## 4. Documentação adicional

- [Metodologia e ambiente de testes](docs/methodology.md) — configuração do experimento, tipos e tamanhos de entrada, metodologia dos benchmarks, hardware e software utilizados, e observações sobre reprodutibilidade.
- [Guia de execução](docs/guide.md) — requisitos, passo a passo de cada experimento (Python, C++, PyCpp) e arquivos de resultado gerados.
- [Resumo de comandos](docs/commands.md) — cheatsheet com todos os comandos, sem explicações, na ordem recomendada de execução.
- [Guia de extensão](docs/extending.md) — orientação para adicionar novos algoritmos ou uma nova linguagem/forma de implementação mantendo a organização e a metodologia do projeto.

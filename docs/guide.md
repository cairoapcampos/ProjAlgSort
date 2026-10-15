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
        1024,
        4096,
        16384,
        32768
    ],
    "tipos_entrada": [
        "crescente",
        "decrescente",
        "aleatoria",
        "reversao_bit"
    ],
    "algoritmos": [
        {
            "id": "radix",
            "nome": "Radix Sort"
        },
        {
            "id": "heap",
            "nome": "Heap Sort"
        },
        {
            "id": "shell",
            "nome": "Shell Sort"
        }
    ],
    "quantidade_execucoes": 15,
    "semente_aleatoria": 42
}
```

Os campos possuem as seguintes funções:

- `tamanhos`: define os tamanhos das entradas utilizadas nos experimentos;
- `tipos_entrada`: define os tipos de entrada que serão gerados e utilizados;
- `algoritmos`: define quais algoritmos participam da execução;
- `quantidade_execucoes`: define a quantidade de execuções cronometradas de cada caso;
- `semente_aleatoria`: define a semente utilizada na geração das entradas aleatórias.

Cada item de `algoritmos` possui:

- `id`: identificador utilizado pelos benchmarks para localizar a função correspondente;
- `nome`: nome utilizado nos arquivos de resultados, tabelas e gráficos.

A presença do algoritmo na lista indica que ele deve participar do experimento. Portanto, para executar apenas um ou dois algoritmos, basta manter somente os itens desejados em `algoritmos`.

O mesmo arquivo é utilizado pela geração das entradas, pelos três benchmarks e pelos scripts de tabelas e gráficos. O script de estatísticas processa os algoritmos que efetivamente estiverem presentes nos arquivos de benchmark.

Dessa forma, os principais parâmetros do experimento podem ser alterados em um único local.

A entrada Reversão de Bit (`reversao_bit`) utiliza a inversão dos bits dos índices para definir a ordem dos valores. Na implementação atual de `generate_inputs.py`, esse tipo de entrada exige que `n` seja uma potência de 2. Por isso, os tamanhos atuais `1024`, `4096`, `16384` e `32768` atendem a essa restrição.

---

## 4. Organização das rodadas

Os resultados de cada execução são isolados em uma pasta própria dentro de:

```text
rounds/
```

O `play.sh` cria automaticamente a próxima rodada disponível:

```text
rounds/round_001/
rounds/round_002/
rounds/round_003/
...
```

A pasta da rodada é criada no início da execução. Se uma etapa falhar ou o processo for interrompido, a pasta parcial permanece e conta na numeração; uma execução posterior cria outra rodada, sem retomar nem remover a anterior.

Cada rodada possui a estrutura:

```text
rounds/round_XXX/
├── config/
│   └── config.json
├── input/
├── results/
│   ├── benchmarks/
│   └── summaries/
├── tables/
│   ├── algorithm_comparison/
│   ├── implementation_comparison/
│   └── input_comparison/
└── graphs/
    ├── algorithm_comparison/
    ├── implementation_comparison/
    └── input_comparison/
```

A cópia de `config.json` armazenada dentro da rodada serve apenas para documentar os parâmetros usados naquela execução.

A forma recomendada de executar o experimento completo é:

```bash
./play.sh
```

Nesse caso, toda a estrutura da rodada é criada automaticamente.

Para executar as etapas manualmente, primeiro crie a estrutura da rodada. No exemplo abaixo será utilizada `round_001`:

```bash
mkdir -p \
    rounds/round_001/config \
    rounds/round_001/input \
    rounds/round_001/results/benchmarks \
    rounds/round_001/results/summaries \
    rounds/round_001/tables \
    rounds/round_001/graphs
```

Em seguida, copie a configuração atual para a rodada:

```bash
cp config/config.json rounds/round_001/config/config.json
```

Os exemplos manuais das próximas seções usam `rounds/round_001`. Se outra rodada estiver sendo utilizada, substitua esse caminho pelo diretório correspondente.

---

## 5. Gerar as entradas

As entradas são geradas de acordo com a configuração descrita na seção **3.1 Configuração do experimento**.

Para gerar os arquivos:

```bash
python scripts/input/generate_inputs.py rounds/round_001
```

Os arquivos serão armazenados em:

```text
rounds/round_001/input/
```

Para cada tamanho configurado, são geradas as entradas indicadas em `tipos_entrada`.

Na configuração atual são gerados quatro tipos:

- `crescente` — valores de `1` até `n`;
- `decrescente` — valores de `n` até `1`;
- `aleatoria` — os valores de `1` até `n` são embaralhados;
- `reversao_bit` (Reversão de Bit) — a posição dos valores é definida pela inversão dos bits dos índices.

As entradas aleatórias utilizam a semente definida em `semente_aleatoria`.

A geração `reversao_bit` (Reversão de Bit) exige tamanhos que sejam potências de 2.

As mesmas entradas devem ser reutilizadas pelas versões Python, PyCpp e Cpp.

---

# 6. Experimento em Python

## 6.1 Executar o benchmark

```bash
python language/python/benchmark_python.py rounds/round_001
```


O arquivo gerado será:

```text
rounds/round_001/results/benchmarks/benchmark_results_python.csv
```

---

## 6.2 Calcular média e desvio padrão

Os scripts de análise são compartilhados entre Python, Cpp e PyCpp. A implementação desejada é informada como argumento.

```bash
python scripts/statistics/calculate_statistics.py python rounds/round_001
```

Será gerado:

```text
rounds/round_001/results/summaries/summary_python.csv
```

---

## 6.3 Gerar as tabelas de comparação entre algoritmos

```bash
python scripts/tables/generate_algorithm_comparison_tables.py python rounds/round_001
```

As tabelas serão armazenadas em:

```text
rounds/round_001/tables/algorithm_comparison/python/
```

---

## 6.4 Gerar os gráficos de comparação entre algoritmos

```bash
python scripts/graphs/generate_algorithm_comparison_graphs.py python rounds/round_001
```

Os gráficos serão armazenados em:

```text
rounds/round_001/graphs/algorithm_comparison/python/
```

São geradas duas figuras para a implementação:

```text
graph_algorithm_comparison_python_normal.png
graph_algorithm_comparison_python_log.png
```

A primeira utiliza escala normal no eixo y e a segunda utiliza escala logarítmica. Cada figura reúne os tipos de entrada configurados em subgráficos. Em cada subgráfico são mostradas as curvas dos algoritmos selecionados, utilizando o tempo médio de execução. O desvio padrão permanece disponível nos arquivos de resumo e nas tabelas, mas não é exibido nesses gráficos.

---

# 7. Experimento em C++

## 7.1 Compilar

A versão C++ e o módulo PyCpp utilizam C++17 em modo Release (`-O3 -DNDEBUG`).
O módulo PyCpp também recebe flags específicas para gerar uma biblioteca compartilhada.

O benchmark em C++ utiliza `nlohmann/json` para ler `config/config.json`. Essa leitura ocorre antes das medições e não faz parte do tempo cronometrado dos algoritmos.

```bash
g++ -std=c++17 -O3 -DNDEBUG \
    language/cpp/benchmark_cpp.cpp \
    language/cpp/sorting_algorithms.cpp \
    -o language/cpp/benchmark_cpp
```

Não é utilizado `-march=native`, mantendo maior portabilidade entre máquinas.

---

## 7.2 Executar o benchmark

```bash
./language/cpp/benchmark_cpp rounds/round_001
```


Será gerado:

```text
rounds/round_001/results/benchmarks/benchmark_results_cpp.csv
```

---

## 7.3 Calcular média e desvio padrão

```bash
python scripts/statistics/calculate_statistics.py cpp rounds/round_001
```

Será gerado:

```text
rounds/round_001/results/summaries/summary_cpp.csv
```

---

## 7.4 Gerar as tabelas de comparação entre algoritmos

```bash
python scripts/tables/generate_algorithm_comparison_tables.py cpp rounds/round_001
```

As tabelas serão armazenadas em:

```text
rounds/round_001/tables/algorithm_comparison/cpp/
```

---

## 7.5 Gerar os gráficos de comparação entre algoritmos

```bash
python scripts/graphs/generate_algorithm_comparison_graphs.py cpp rounds/round_001
```

Os gráficos serão armazenados em:

```text
rounds/round_001/graphs/algorithm_comparison/cpp/
```

São geradas duas figuras para a implementação:

```text
graph_algorithm_comparison_cpp_normal.png
graph_algorithm_comparison_cpp_log.png
```

A primeira utiliza escala normal no eixo y e a segunda utiliza escala logarítmica. Cada figura reúne os tipos de entrada configurados em subgráficos. Em cada subgráfico são mostradas as curvas dos algoritmos selecionados, utilizando o tempo médio de execução. O desvio padrão permanece disponível nos arquivos de resumo e nas tabelas, mas não é exibido nesses gráficos.

---

# 8. Experimento Python com C++ e nanobind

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
sorting_algorithms_binding
```

---

## 8.1 Limpar uma compilação anterior

Antes de recompilar:

```bash
rm -rf language/pycpp/build
```

Caso exista uma biblioteca antiga:

```bash
rm -f language/pycpp/sorting_algorithms_binding*.so
```

---

## 8.2 Configurar o projeto com CMake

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

## 8.3 Compilar a biblioteca

```bash
cmake --build language/pycpp/build -j$(nproc)
```

Ao final, será gerado um módulo semelhante a:

```text
sorting_algorithms_binding.cpython-310-x86_64-linux-gnu.so
```

O nome pode variar conforme a versão do Python e a arquitetura.

Caso seja desejado um nome mais simples, ele pode ser renomeado para:

```text
sorting_algorithms_binding.so
```

Use:

```bash
mv language/pycpp/sorting_algorithms_binding*.so \
   language/pycpp/sorting_algorithms_binding.so
```

Esse comando deve ser executado após a compilação e depois da remoção de bibliotecas antigas, conforme indicado anteriormente.

O módulo deve ter sido definido no C++ como:

```cpp
NB_MODULE(sorting_algorithms_binding, m)
```

---

## 8.4 Executar o benchmark PyCpp

Na versão PyCpp, o tempo medido inclui a chamada ao módulo C++ e as conversões de dados entre a lista Python e o `std::vector<int>` utilizado pela implementação C++.

```bash
python language/pycpp/benchmark_pycpp.py rounds/round_001
```


Será gerado:

```text
rounds/round_001/results/benchmarks/benchmark_results_pycpp.csv
```

---

## 8.5 Calcular média e desvio padrão

```bash
python scripts/statistics/calculate_statistics.py pycpp rounds/round_001
```

Será gerado:

```text
rounds/round_001/results/summaries/summary_pycpp.csv
```

---

## 8.6 Gerar as tabelas de comparação entre algoritmos

```bash
python scripts/tables/generate_algorithm_comparison_tables.py pycpp rounds/round_001
```

As tabelas serão armazenadas em:

```text
rounds/round_001/tables/algorithm_comparison/pycpp/
```

---

## 8.7 Gerar os gráficos de comparação entre algoritmos

```bash
python scripts/graphs/generate_algorithm_comparison_graphs.py pycpp rounds/round_001
```

Os gráficos serão armazenados em:

```text
rounds/round_001/graphs/algorithm_comparison/pycpp/
```

São geradas duas figuras para a implementação:

```text
graph_algorithm_comparison_pycpp_normal.png
graph_algorithm_comparison_pycpp_log.png
```

A primeira utiliza escala normal no eixo y e a segunda utiliza escala logarítmica. Cada figura reúne os tipos de entrada configurados em subgráficos. Em cada subgráfico são mostradas as curvas dos algoritmos selecionados, utilizando o tempo médio de execução. O desvio padrão permanece disponível nos arquivos de resumo e nas tabelas, mas não é exibido nesses gráficos.

---

## 8.8 Gerar as tabelas comparativas entre tipos de entrada

As tabelas de comparação entre tipos de entrada são geradas separadamente para cada implementação. Para PyCpp:

```bash
python scripts/tables/generate_input_comparison_tables.py pycpp rounds/round_001
```

As tabelas serão armazenadas em:

```text
rounds/round_001/tables/input_comparison/pycpp/
```

Para cada algoritmo configurado, é gerada uma tabela que reúne os tipos de entrada ao longo dos tamanhos avaliados. Cada tipo de entrada possui colunas de tempo médio de execução e desvio padrão.

Com os três algoritmos da configuração atual, são geradas 3 tabelas para cada implementação:

```text
table_input_comparison_radix_sort_pycpp.png
table_input_comparison_heap_sort_pycpp.png
table_input_comparison_shell_sort_pycpp.png
```

O mesmo comando pode ser utilizado para `python` e `cpp`, substituindo o primeiro argumento.

---

## 8.9 Gerar os gráficos comparativos entre tipos de entrada

Para PyCpp:

```bash
python scripts/graphs/generate_input_comparison_graphs.py pycpp rounds/round_001
```

Os gráficos serão armazenados em:

```text
rounds/round_001/graphs/input_comparison/pycpp/
```

Para cada algoritmo configurado, são gerados dois gráficos: um em escala normal e outro em escala logarítmica. Em cada gráfico, cada linha representa um tipo de entrada.

Com os três algoritmos da configuração atual, são gerados 6 gráficos para cada implementação.

---

## 8.10 Gerar as tabelas comparativas entre Python, PyCpp e Cpp

Depois que os três arquivos de resumo tiverem sido gerados:

```text
rounds/round_001/results/summaries/summary_python.csv
rounds/round_001/results/summaries/summary_pycpp.csv
rounds/round_001/results/summaries/summary_cpp.csv
```

execute:

```bash
python scripts/tables/generate_implementation_comparison_tables.py rounds/round_001
```

O script compara diretamente as três formas de implementação:

```text
Python
PyCpp
Cpp
```

Para cada algoritmo e tipo de entrada, é gerada uma tabela contendo:

- tamanho da entrada;
- tempo médio de execução;
- desvio padrão.

São considerados os algoritmos e os tipos de entrada definidos na configuração do experimento.

A quantidade de tabelas comparativas corresponde a:

```text
quantidade de algoritmos configurados × quantidade de tipos de entrada
```

Com os três algoritmos e os quatro tipos de entrada da configuração apresentada neste guia, são geradas 12 tabelas comparativas.

As tabelas são organizadas em uma subpasta para cada algoritmo:

```text
rounds/round_001/tables/implementation_comparison/
├── radix_sort/
│   ├── table_implementation_comparison_radix_sort_crescente.png
│   ├── table_implementation_comparison_radix_sort_decrescente.png
│   ├── table_implementation_comparison_radix_sort_aleatoria.png
│   └── table_implementation_comparison_radix_sort_reversao_bit.png
├── heap_sort/
│   ├── table_implementation_comparison_heap_sort_crescente.png
│   ├── table_implementation_comparison_heap_sort_decrescente.png
│   ├── table_implementation_comparison_heap_sort_aleatoria.png
│   └── table_implementation_comparison_heap_sort_reversao_bit.png
└── shell_sort/
    ├── table_implementation_comparison_shell_sort_crescente.png
    ├── table_implementation_comparison_shell_sort_decrescente.png
    ├── table_implementation_comparison_shell_sort_aleatoria.png
    └── table_implementation_comparison_shell_sort_reversao_bit.png
```

Cada subpasta reúne as tabelas referentes ao mesmo algoritmo para os diferentes tipos de entrada.

Essas tabelas permitem comparar diretamente os resultados de Python puro, Python utilizando a biblioteca C++ por meio do nanobind e C++ puro.

---

## 8.11 Gerar os gráficos comparativos entre Python, PyCpp e Cpp

Depois que os três arquivos de resumo tiverem sido gerados:

```text
rounds/round_001/results/summaries/summary_python.csv
rounds/round_001/results/summaries/summary_pycpp.csv
rounds/round_001/results/summaries/summary_cpp.csv
```

execute:

```bash
python scripts/graphs/generate_implementation_comparison_graphs.py rounds/round_001
```

O script compara diretamente as três formas de implementação:

```text
Python
PyCpp
Cpp
```

Para cada algoritmo configurado são geradas duas figuras:

- uma figura em escala normal;
- uma figura em escala logarítmica.

Cada figura reúne os tipos de entrada configurados em subgráficos. Em cada subgráfico são mostradas as curvas de `Python`, `PyCpp` e `Cpp`, utilizando o tempo médio de execução. O desvio padrão não é exibido nos gráficos comparativos.

São considerados os algoritmos e os tipos de entrada definidos na configuração do experimento.

A quantidade de figuras comparativas corresponde a:

```text
quantidade de algoritmos configurados × 2 escalas
```

Com os três algoritmos da configuração atual, são geradas 6 figuras comparativas.

Os gráficos também são organizados em uma subpasta para cada algoritmo:

```text
rounds/round_001/graphs/implementation_comparison/
├── radix_sort/
│   ├── graph_implementation_comparison_radix_sort_normal.png
│   └── graph_implementation_comparison_radix_sort_log.png
├── heap_sort/
│   ├── graph_implementation_comparison_heap_sort_normal.png
│   └── graph_implementation_comparison_heap_sort_log.png
└── shell_sort/
    ├── graph_implementation_comparison_shell_sort_normal.png
    └── graph_implementation_comparison_shell_sort_log.png
```

Cada subpasta reúne as duas escalas do mesmo algoritmo: normal e logarítmica.

Esses gráficos permitem comparar diretamente o desempenho de Python puro, Python utilizando a biblioteca C++ por meio do nanobind e C++ puro nos quatro tipos de entrada.

---

# 9. Arquivos de resultados

Após executar os três experimentos, a pasta de resultados da rodada deverá conter:

```text
rounds/round_001/results/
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
Radix Sort,crescente,1024,1,0.123456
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

Para orientações sobre como adicionar novos algoritmos ou uma nova linguagem/forma de implementação, veja o [guia de extensão](extending.md).

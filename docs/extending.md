# Guia de extensão do projeto

Este documento descreve, de forma geral, como estender o ProjAlgSort com um novo algoritmo de ordenação ou com uma nova linguagem/forma de implementação.

O objetivo não é apresentar a implementação de um algoritmo ou de uma linguagem específica, mas mostrar quais partes do projeto precisam permanecer integradas para que os novos testes sigam a mesma metodologia.

---

## 1. Visão geral da arquitetura

O projeto separa três responsabilidades principais:

```text
configuração do experimento
        ↓
execução dos benchmarks
        ↓
análise e comparação dos resultados
```

A configuração central fica em:

```text
config/config.json
```

Os benchmarks devem utilizar os mesmos arquivos de entrada e produzir resultados com o mesmo formato. Dessa forma, os scripts de estatísticas, tabelas e gráficos podem trabalhar sobre uma estrutura comum.


As execuções são organizadas em `rounds/<rodada>/`. Cada rodada concentra as entradas e todas as saídas produzidas naquela execução, além de uma cópia da configuração usada para documentação:

```text
rounds/<rodada>/
├── config/
├── input/
├── results/
├── tables/
└── graphs/
```

O `play.sh` cria essas pastas automaticamente e repassa o diretório da rodada aos demais programas.

### 1.1 Fluxo de execução

O `play.sh` coordena a execução completa do experimento. De forma simplificada, o fluxo é:

```text
play.sh
│
├──→ scripts/input/generate_inputs.py
│
├──→ language/python/benchmark_python.py
├──→ language/cpp/benchmark_cpp
├──→ language/pycpp/benchmark_pycpp.py
│
├──→ scripts/statistics/calculate_statistics.py
│
├──→ scripts/tables/generate_algorithm_comparison_tables.py
├──→ scripts/graphs/generate_algorithm_comparison_graphs.py
├──→ scripts/tables/generate_input_comparison_tables.py
├──→ scripts/graphs/generate_input_comparison_graphs.py
├──→ scripts/tables/generate_implementation_comparison_tables.py
└──→ scripts/graphs/generate_implementation_comparison_graphs.py
```

Esse diagrama representa **a ordem geral de execução**, e não as dependências entre os arquivos.

### 1.2 Fluxo de dados e dependências

A árvore abaixo representa as principais relações entre configuração, código, entradas, benchmarks e resultados.

```text
config/config.json
│
├──→ scripts/input/generate_inputs.py
│       │
│       └──→ rounds/<rodada>/input/*.csv
│               │
│               ├──→ language/python/benchmark_python.py
│               │       │
│               │       └──← language/python/sorting_algorithms.py
│               │
│               ├──→ language/cpp/benchmark_cpp
│               │
│               └──→ language/pycpp/benchmark_pycpp.py
│
├──→ language/python/benchmark_python.py
├──→ language/cpp/benchmark_cpp
├──→ language/pycpp/benchmark_pycpp.py
├──→ scripts/tables/generate_algorithm_comparison_tables.py
├──→ scripts/graphs/generate_algorithm_comparison_graphs.py
├──→ scripts/tables/generate_input_comparison_tables.py
├──→ scripts/graphs/generate_input_comparison_graphs.py
├──→ scripts/tables/generate_implementation_comparison_tables.py
└──→ scripts/graphs/generate_implementation_comparison_graphs.py


language/cpp/benchmark_cpp.cpp
language/cpp/sorting_algorithms.cpp
language/cpp/sorting_algorithms.hpp
        │
        └──→ compilação
                │
                └──→ language/cpp/benchmark_cpp


language/pycpp/bindings.cpp
language/pycpp/CMakeLists.txt
language/cpp/sorting_algorithms.cpp
language/cpp/sorting_algorithms.hpp
        │
        └──→ build com CMake/nanobind
                │
                └──→ language/pycpp/sorting_algorithms_binding.so
                        │
                        └──→ language/pycpp/benchmark_pycpp.py


language/python/benchmark_python.py
└──→ rounds/<rodada>/results/benchmarks/benchmark_results_python.csv

language/pycpp/benchmark_pycpp.py
└──→ rounds/<rodada>/results/benchmarks/benchmark_results_pycpp.csv

language/cpp/benchmark_cpp
└──→ rounds/<rodada>/results/benchmarks/benchmark_results_cpp.csv


rounds/<rodada>/results/benchmarks/benchmark_results_python.csv
rounds/<rodada>/results/benchmarks/benchmark_results_pycpp.csv
rounds/<rodada>/results/benchmarks/benchmark_results_cpp.csv
        │
        └──→ scripts/statistics/calculate_statistics.py
                │
                ├──→ rounds/<rodada>/results/summaries/summary_python.csv
                ├──→ rounds/<rodada>/results/summaries/summary_pycpp.csv
                └──→ rounds/<rodada>/results/summaries/summary_cpp.csv


rounds/<rodada>/results/summaries/summary_*.csv
│
├──→ scripts/tables/generate_algorithm_comparison_tables.py
│       └──→ rounds/<rodada>/tables/algorithm_comparison/<implementacao>/*.png
│
├──→ scripts/graphs/generate_algorithm_comparison_graphs.py
│       └──→ rounds/<rodada>/graphs/algorithm_comparison/<implementacao>/*.png
│
├──→ scripts/tables/generate_input_comparison_tables.py
│       └──→ rounds/<rodada>/tables/input_comparison/<implementacao>/*.png
│
├──→ scripts/graphs/generate_input_comparison_graphs.py
│       └──→ rounds/<rodada>/graphs/input_comparison/<implementacao>/*.png
│
├──→ scripts/tables/generate_implementation_comparison_tables.py
│       └──→ rounds/<rodada>/tables/implementation_comparison/<algoritmo>/*.png
│
└──→ scripts/graphs/generate_implementation_comparison_graphs.py
        └──→ rounds/<rodada>/graphs/implementation_comparison/<algoritmo>/*.png
```

Na árvore:

- `──→` indica fornecimento de configuração, dados ou geração de uma saída;
- `──←` indica uma dependência de código ou módulo;
- `config/config.json` aparece em vários ramos porque é compartilhado pelos benchmarks e pelos scripts de tabelas e gráficos;
- `language/cpp/benchmark_cpp.cpp` representa o código-fonte do benchmark, enquanto `language/cpp/benchmark_cpp` representa o executável gerado e efetivamente executado;
- `language/cpp/sorting_algorithms.cpp` e `sorting_algorithms.hpp` participam tanto da compilação do C++ puro quanto do build do módulo PyCpp, pois as duas formas reutilizam as mesmas implementações C++;
- `language/pycpp/sorting_algorithms_binding.so` é gerado pelo build com CMake/nanobind e depois importado por `benchmark_pycpp.py`;
- `scripts/statistics/calculate_statistics.py` recebe os arquivos brutos de benchmark e produz os resumos utilizados nas etapas seguintes.

### 1.3 Matriz de impacto

A tabela abaixo resume quais arquivos normalmente precisam ser avaliados para cada tipo de alteração.

| Alteração | Arquivos principais | Normalmente não precisa alterar |
|---|---|---|
| Adicionar algoritmo | `config/config.json`, `language/python/sorting_algorithms.py`, `language/cpp/sorting_algorithms.hpp`, `language/cpp/sorting_algorithms.cpp`, `language/cpp/benchmark_cpp.cpp`, `language/pycpp/bindings.cpp` | scripts de estatísticas, tabelas, gráficos e geração das entradas |
| Adicionar implementação | `language/<identificador>/`, scripts de análise que validam implementações, scripts comparativos e `play.sh` | implementações dos algoritmos das outras linguagens |
| Alterar tamanhos | `config/config.json` | código dos algoritmos e scripts de análise; se `reversao_bit` (Reversão de Bit) estiver ativo, os tamanhos devem permanecer potências de 2 |
| Alterar quantidade de execuções | `config/config.json` | código dos algoritmos e geração das entradas |
| Alterar tipos de entrada existentes | `config/config.json` | código dos algoritmos |
| Criar um novo tipo de entrada | `config/config.json` e, quando necessário, `scripts/input/generate_inputs.py` | implementações dos algoritmos, se aceitarem o mesmo formato de entrada |
| Alterar metodologia de medição | benchmarks afetados e `docs/methodology.md` | geração das entradas, se os dados permanecerem iguais |
| Alterar formato dos resultados | benchmarks e scripts de análise que leem os CSVs | código dos algoritmos, se a interface deles não mudar |

A matriz indica os pontos de impacto mais prováveis. Dependendo da mudança, outros arquivos de documentação ou build também podem precisar ser atualizados.

---

## 2. Adicionar um novo algoritmo

### 2.1 Registrar o algoritmo na configuração

Os algoritmos participantes são definidos na lista `algoritmos` de `config/config.json`.

Cada algoritmo possui:

```json
{
    "id": "<identificador>",
    "nome": "<nome exibido>"
}
```

O campo `id` é utilizado pelos benchmarks para localizar a função correspondente.

O campo `nome` é utilizado nos arquivos de resultados, tabelas e gráficos.

A convenção atual dos benchmarks Python e PyCpp é formar o nome da função acrescentando `_sort` ao identificador:

```text
<id> → <id>_sort
```

Portanto, o identificador escolhido deve permanecer consistente em todas as implementações.

#### Convenções de nomes

Recomenda-se que o campo `id`:

- seja único no arquivo de configuração;
- utilize letras minúsculas;
- não contenha espaços;
- utilize `_` quando for necessário separar palavras.

Exemplos:

```text
radix
heap
shell
merge_sort
```

O `id` é um identificador técnico utilizado para relacionar a configuração às funções disponíveis. Já o campo `nome` é o rótulo apresentado nos CSVs, tabelas e gráficos.

Por isso, o mesmo algoritmo deve manter o mesmo `id` e o mesmo `nome` em todas as implementações comparadas. Também é recomendável evitar alterar o `nome` entre execuções que serão analisadas em conjunto, pois isso faria o mesmo algoritmo aparecer com rótulos diferentes nos resultados.

---

### 2.2 Disponibilizar o algoritmo em Python

A implementação Python dos algoritmos fica em:

```text
language/python/sorting_algorithms.py
```

Um novo algoritmo deve seguir a mesma interface esperada por `benchmark_python.py`.

Como o benchmark localiza dinamicamente a função a partir do `id` definido no JSON, não é necessário criar uma nova lista fixa de algoritmos no benchmark.

---

### 2.3 Disponibilizar o algoritmo em C++

As implementações C++ ficam em:

```text
language/cpp/sorting_algorithms.hpp
language/cpp/sorting_algorithms.cpp
```

Além de declarar e implementar o novo algoritmo, seu `id` deve ser relacionado à função correspondente na lista de algoritmos disponíveis de:

```text
language/cpp/benchmark_cpp.cpp
```

Essa relação permite que o benchmark C++ selecione somente os algoritmos presentes em `config/config.json`.

---

### 2.4 Disponibilizar o algoritmo no módulo PyCpp

O PyCpp utiliza as implementações C++ e as expõe ao Python por meio de:

```text
language/pycpp/bindings.cpp
```

O novo algoritmo deve ser disponibilizado pelo módulo nanobind com um nome compatível com a convenção usada pelo benchmark:

```text
<id>_sort
```

Se a implementação permanecer nos mesmos arquivos C++ já compilados pelo módulo, a estrutura geral do `CMakeLists.txt` pode continuar a mesma. Caso sejam criados novos arquivos-fonte, eles também deverão ser incluídos no processo de compilação.

---

### 2.5 Manter o algoritmo disponível nas implementações comparadas

O `config.json` é compartilhado pelos benchmarks Python, Cpp e PyCpp.

Por isso, um algoritmo incluído na lista `algoritmos` deve estar disponível em todas as implementações que serão executadas na comparação.

Caso o identificador configurado não esteja disponível em uma das implementações, o benchmark correspondente deve interromper a execução em vez de produzir uma comparação incompleta.

---

### 2.6 Análise dos resultados

Mantendo o mesmo `nome` do algoritmo nos arquivos CSV, o script:

```text
scripts/statistics/calculate_statistics.py
```

processa automaticamente os registros encontrados.

Os geradores de tabelas e gráficos organizam os resultados em três perspectivas:

```text
algorithm_comparison       algoritmos de uma implementação, por tipo de entrada
input_comparison           tipos de entrada de uma implementação, por algoritmo
implementation_comparison Python, PyCpp e Cpp, por algoritmo e tipo de entrada
```

Os geradores `algorithm_comparison` e `input_comparison` recebem o identificador da implementação e o diretório da rodada. Os geradores `implementation_comparison` recebem somente o diretório da rodada, pois leem os resumos das três implementações.

Todos utilizam os algoritmos e tipos de entrada definidos em `config/config.json`. Assim, adicionar um novo algoritmo não exige criar scripts de análise; os geradores produzem os arquivos correspondentes a partir dos resumos da rodada.


### 2.7 O que normalmente não precisa ser alterado

Ao adicionar apenas um novo algoritmo, normalmente não é necessário alterar:

```text
scripts/statistics/calculate_statistics.py
scripts/tables/generate_algorithm_comparison_tables.py
scripts/graphs/generate_algorithm_comparison_graphs.py
scripts/tables/generate_input_comparison_tables.py
scripts/graphs/generate_input_comparison_graphs.py
scripts/tables/generate_implementation_comparison_tables.py
scripts/graphs/generate_implementation_comparison_graphs.py
```

O script de estatísticas processa os algoritmos presentes nos arquivos CSV, enquanto os scripts de tabelas e gráficos utilizam a lista `algoritmos` definida em `config/config.json`.

Também não é necessário alterar `scripts/input/generate_inputs.py` apenas por causa da inclusão de um novo algoritmo, pois os mesmos arquivos de entrada são reutilizados por todos eles.

Esses arquivos só precisam ser modificados se a extensão alterar o formato dos dados, a organização das implementações, os tipos de entrada ou a própria metodologia de análise.

---

## 3. Adicionar uma nova linguagem ou forma de implementação

No projeto atual, Python, Cpp e PyCpp são tratados como implementações diferentes do mesmo experimento.

Uma nova linguagem ou uma nova forma de implementação deve seguir o mesmo princípio.

### 3.1 Criar uma pasta própria

A nova implementação deve possuir uma pasta em:

```text
language/<identificador>/
```

Essa pasta pode conter os arquivos-fonte, arquivos de build e o benchmark necessários para a tecnologia utilizada.

A organização interna pode variar de acordo com a linguagem, desde que o benchmark siga o mesmo contrato experimental.

---

### 3.2 Ler a configuração do experimento

O novo benchmark deve utilizar:

```text
config/config.json
```

para obter os parâmetros compartilhados do experimento:

- tamanhos das entradas;
- tipos de entrada;
- algoritmos selecionados;
- quantidade de execuções;
- semente utilizada na geração das entradas aleatórias.

O código responsável pela geração das entradas permanece centralizado em:

```text
scripts/input/generate_inputs.py
```

Portanto, a nova implementação deve reutilizar os mesmos arquivos CSV da rodada já utilizados pelas demais versões.

---

### 3.3 Manter a mesma metodologia

Para que os resultados possam ser comparados, o novo benchmark deve preservar os mesmos princípios utilizados pelas implementações existentes:

- uma execução de aquecimento não contabilizada;
- quantidade de execuções cronometradas definida no `config.json`;
- cópia ou preparação da entrada fora da região cronometrada;
- validação do resultado fora da região cronometrada;
- medição em milissegundos;
- mesmos arquivos de entrada;
- mesma seleção de algoritmos.

A API de medição pode variar conforme a linguagem, mas deve utilizar uma fonte de tempo apropriada para benchmarks e medir somente a região definida pela metodologia.

Caso uma nova forma de implementação possua custos próprios de integração, como conversões ou chamadas entre linguagens, deve ser documentado claramente se esses custos fazem ou não parte da medição.

---

### 3.4 Produzir o mesmo formato de benchmark

O arquivo de resultados deve seguir o padrão:

```text
rounds/<rodada>/results/benchmarks/benchmark_results_<identificador>.csv
```

e utilizar as colunas:

```text
algoritmo,entrada,n,execucao,tempo_ms
```

Cada linha representa uma execução cronometrada.

Manter esse formato é importante porque ele permite reutilizar a etapa de análise estatística.

---

### 3.5 Integrar o cálculo das estatísticas

O script:

```text
scripts/statistics/calculate_statistics.py
```

recebe atualmente o identificador da implementação como argumento.

Para reconhecer uma nova implementação, é necessário acrescentar seu identificador e seu rótulo à configuração de implementações aceita pelo script.

O resumo seguirá o padrão:

```text
rounds/<rodada>/results/summaries/summary_<identificador>.csv
```

com as colunas:

```text
algoritmo,entrada,n,media_ms,desvio_padrao_ms
```

---

### 3.6 Integrar tabelas e gráficos por implementação

Os scripts:

```text
scripts/tables/generate_algorithm_comparison_tables.py
scripts/graphs/generate_algorithm_comparison_graphs.py
scripts/tables/generate_input_comparison_tables.py
scripts/graphs/generate_input_comparison_graphs.py
```

recebem o identificador da implementação e o diretório da rodada. Eles validam o identificador e leem `summary_<identificador>.csv`.

Para gerar esses relatórios para a nova implementação, seu identificador e rótulo devem ser adicionados às listas aceitas pelos quatro scripts.

Os arquivos poderão então ser organizados em:

```text
rounds/<rodada>/tables/algorithm_comparison/<identificador>/
rounds/<rodada>/graphs/algorithm_comparison/<identificador>/
rounds/<rodada>/tables/input_comparison/<identificador>/
rounds/<rodada>/graphs/input_comparison/<identificador>/
```

Os gráficos de comparação entre algoritmos reúnem os tipos de entrada em subgráficos e mostram os algoritmos configurados. Os gráficos de comparação entre entradas produzem duas figuras por algoritmo, uma em escala normal e outra em escala logarítmica.

---

### 3.7 Integrar as comparações entre implementações

Os scripts comparativos atuais foram construídos para:

```text
Python
PyCpp
Cpp
```

Se a nova implementação também fizer parte da comparação entre implementações, será necessário incluí-la em:

```text
scripts/tables/generate_implementation_comparison_tables.py
scripts/graphs/generate_implementation_comparison_graphs.py
```

Isso inclui a leitura do novo arquivo `summary_<identificador>.csv`, a inclusão do rótulo da implementação e a atualização das séries exibidas. Esses scripts recebem somente o diretório da rodada.

Os resultados são separados por algoritmo. As tabelas geram arquivos por tipo de entrada, enquanto cada gráfico reúne os tipos de entrada em subgráficos.

As saídas ficam sob:

```text
rounds/<rodada>/tables/implementation_comparison/<algoritmo>/
rounds/<rodada>/graphs/implementation_comparison/<algoritmo>/
```

Para cada algoritmo configurado são produzidas duas figuras: uma em escala normal e outra em escala logarítmica. Cada figura compara Python, PyCpp e Cpp para cada tipo de entrada.

Ao ampliar essa parte do projeto, é importante preservar a correspondência entre:

```text
algoritmo
tipo de entrada
tamanho
```

antes de comparar os tempos.

---

### 3.8 Integrar a execução completa

Se a nova implementação fizer parte da execução automatizada, acrescente uma etapa correspondente em:

```text
play.sh
```

Essa etapa deve conter, conforme necessário:

```text
compilação ou preparação
        ↓
benchmark
        ↓
cálculo das estatísticas
        ↓
tabelas
        ↓
gráficos
```

Linguagens que exigem compilação também devem utilizar opções de build documentadas e consistentes com a finalidade do experimento.

---

## 4. Dependências e documentação

Ao adicionar uma nova linguagem ou tecnologia, atualize quando necessário:

```text
requirements.txt
README.md
docs/guide.md
docs/commands.md
docs/methodology.md
```

Dependências do sistema operacional não devem ser adicionadas ao `requirements.txt`, que é destinado às dependências Python.

Também registre as versões relevantes de compiladores, runtimes, bibliotecas ou ferramentas utilizadas nos experimentos.

---

## 5. Contratos que devem ser preservados

Independentemente da linguagem ou algoritmo adicionado, a extensão deve preservar:

### Configuração

```text
config/config.json
```

como ponto central dos parâmetros do experimento.

### Entradas

As mesmas entradas devem ser reutilizadas por todas as implementações comparadas.

### Benchmark

O arquivo bruto deve seguir:

```text
algoritmo,entrada,n,execucao,tempo_ms
```

### Resumo estatístico

O arquivo de resumo deve seguir:

```text
algoritmo,entrada,n,media_ms,desvio_padrao_ms
```

### Identificação dos algoritmos

O mesmo algoritmo deve utilizar o mesmo `nome` em todas as implementações.

### Metodologia

A região cronometrada, o aquecimento, a quantidade de execuções e as validações devem permanecer equivalentes entre as implementações.

---

## 6. Checklist para adicionar um algoritmo

```text
[ ] adicionar id e nome em config/config.json
[ ] implementar o algoritmo em Python
[ ] implementar/declarar o algoritmo em C++
[ ] registrar o id no benchmark C++
[ ] expor o algoritmo no bindings.cpp
[ ] verificar o build PyCpp
[ ] executar os três benchmarks
[ ] confirmar os arquivos CSV
[ ] confirmar que somente os algoritmos configurados aparecem nos resultados
[ ] utilizar uma nova rodada para manter os resultados separados, quando necessário
[ ] gerar estatísticas, tabelas e gráficos
```

---

## 7. Checklist para adicionar uma implementação

```text
[ ] criar language/<identificador>/
[ ] criar o benchmark da nova implementação
[ ] reutilizar config/config.json
[ ] reutilizar os mesmos arquivos de entrada
[ ] manter a metodologia de medição
[ ] gerar benchmark_results_<identificador>.csv
[ ] registrar a implementação em calculate_statistics.py
[ ] registrar a implementação nos geradores de `algorithm_comparison` e `input_comparison`
[ ] incluir a implementação nos geradores de `implementation_comparison`, se necessário
[ ] integrar play.sh, se necessário
[ ] confirmar que a nova implementação aparece nos CSVs, tabelas e gráficos esperados
[ ] utilizar uma nova rodada para manter os resultados separados, quando necessário
[ ] atualizar dependências e documentação
```

---

## 8. Teste recomendado após uma extensão

Se o teste for executado manualmente, em vez de utilizar o `play.sh`, crie previamente a estrutura da rodada conforme descrito no [guia de execução](guide.md) ou no [resumo de comandos](commands.md).

### 8.1 Resultados de execuções anteriores

Ao alterar a seleção de algoritmos ou tipos de entrada, recomenda-se iniciar uma nova rodada para preservar separadamente os resultados de cada configuração.

Como cada execução utiliza uma pasta própria em `rounds/`, os arquivos de benchmark, resumos, tabelas e gráficos de uma rodada não são misturados com os de execuções anteriores.

Por isso, antes de uma execução oficial, utilize uma nova rodada para evitar misturar os resultados da configuração atual com execuções anteriores.

### 8.2 Teste reduzido

Antes de executar o experimento completo, é recomendável utilizar uma configuração reduzida, por exemplo:

```text
1 algoritmo
1 tipo de entrada
1 ou 2 tamanhos pequenos
```

Se `reversao_bit` (Reversão de Bit) estiver entre os tipos de entrada do teste reduzido, utilize tamanhos que sejam potências de 2.

Depois de confirmar que:

- o benchmark executa;
- a ordenação é validada;
- o CSV possui o formato esperado;
- as estatísticas são calculadas;
- as tabelas e os gráficos são gerados;

a configuração completa pode ser restaurada.

Esse procedimento facilita a identificação de problemas de integração sem alterar a metodologia do experimento final.

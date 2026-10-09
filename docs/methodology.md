# Metodologia e ambiente de testes

## 1. Tipos e tamanhos das entradas

São utilizados quatro tipos de entrada:

- crescente;
- decrescente;
- aleatória;
- bit-reversal.

Os tamanhos utilizados são:

- 2<sup>10</sup> = 1.024;
- 2<sup>12</sup> = 4.096;
- 2<sup>14</sup> = 16.384;
- 2<sup>15</sup> = 32.768.

As entradas crescente, decrescente e aleatória utilizam os valores inteiros de `1` até `n`. A entrada aleatória é embaralhada com a semente fixa `42`, garantindo reprodutibilidade.

### Entrada bit-reversal

Na entrada `bit_reversal`, cada posição da sequência é associada ao índice obtido ao inverter os bits de sua posição original. Se o tamanho for `n = 2^p`, cada índice entre `0` e `n - 1` é representado com exatamente `p` bits. O índice invertido determina o valor colocado naquela posição; como as entradas do projeto usam os valores de `1` até `n`, soma-se `1` ao índice invertido.

Por exemplo, para `n = 8`, os índices são representados com três bits. A tabela mostra a posição percorrida pelo gerador, sua representação binária, os bits invertidos e o valor acrescentado à sequência:

| Posição `i` | Bits de `i` | Bits invertidos | Valor gerado |
|---:|:---:|:---:|---:|
| 0 | `000` | `000` | 1 |
| 1 | `001` | `100` | 5 |
| 2 | `010` | `010` | 3 |
| 3 | `011` | `110` | 7 |
| 4 | `100` | `001` | 2 |
| 5 | `101` | `101` | 6 |
| 6 | `110` | `011` | 4 |
| 7 | `111` | `111` | 8 |

Assim, a entrada gerada para esse exemplo é `[1, 5, 3, 7, 2, 6, 4, 8]`. Nos tamanhos utilizados pelo projeto, essa inversão produz uma permutação que não é crescente nem decrescente, distribuindo índices de diferentes regiões do intervalo ao longo da sequência.

A construção clássica exige que `n` seja uma potência de 2. Nesse caso, inverter os `p` bits de qualquer índice produz outro índice válido entre `0` e `n - 1`, de modo que cada valor aparece exatamente uma vez. Para tamanhos que não são potências de 2, a inversão usando o número mínimo de bits pode produzir índices fora desse intervalo; seria necessário definir uma regra diferente para adaptar a permutação. Essa restrição pertence à geração da entrada `bit_reversal`, não aos algoritmos de ordenação, que podem ordenar vetores de qualquer tamanho.

Por esse motivo, os quatro tamanhos atuais foram escolhidos como potências de 2.

Os tamanhos, os tipos de entrada, os algoritmos participantes e a semente utilizada na geração das entradas são definidos em:

```text
config/config.json
```

Os mesmos arquivos de entrada são utilizados pelas três versões do experimento.


Ao iniciar o `play.sh`, é criada uma pasta própria para a rodada dentro de `rounds/`. Quando a execução termina com sucesso, ela contém as entradas, os resultados, as tabelas e os gráficos produzidos. Se uma etapa falhar ou a execução for interrompida, a pasta parcial permanece e ocupa seu número; uma execução posterior cria outra rodada e não retoma nem remove a anterior.

Uma rodada possui, de forma geral:

```text
rounds/round_XXX/
├── config/
├── input/
├── results/
├── tables/
└── graphs/
```

A configuração operacional continua sendo `config/config.json`. No início da execução, o `play.sh` copia esse arquivo para `rounds/round_XXX/config/config.json`, preservando um registro da configuração utilizada naquela rodada.

### 1.1 Algoritmos

Atualmente, o projeto disponibiliza:

- Radix Sort;
- Heap Sort;
- Shell Sort.

Os algoritmos que participam de cada execução são definidos pela lista `algoritmos` de `config/config.json`. A presença de um algoritmo nessa lista indica que ele deve ser executado. Dessa forma, uma execução pode utilizar um, dois ou os três algoritmos disponíveis sem alterar os scripts de benchmark.

Cada algoritmo possui um `id`, utilizado para relacionar a configuração à função correspondente, e um `nome`, utilizado nos arquivos de resultados, tabelas e gráficos.

---

## 2. Metodologia dos benchmarks

Para cada combinação de:

```text
implementação × algoritmo configurado × tipo de entrada × tamanho
```

são realizadas:

- 1 execução de aquecimento, não contabilizada;
- 15 execuções cronometradas, conforme definido em `config/config.json`.

A cópia da entrada é realizada antes da medição.

A validação da ordenação é realizada depois da medição.

Assim, o tempo registrado corresponde apenas à execução do algoritmo ou, no caso do PyCpp, à chamada ao módulo C++ incluindo a passagem entre Python e C++.

Os tempos são armazenados em milissegundos.

O resumo de cada experimento contém:

- tempo médio de execução;
- desvio padrão amostral.

As tabelas utilizam essas duas estatísticas. Nos gráficos atuais, são representados apenas os tempos médios; o desvio padrão não é exibido nas curvas.

Para cada implementação são geradas duas figuras de comparação entre algoritmos: uma em escala normal e outra em escala logarítmica. Cada figura contém um subgráfico para cada tipo de entrada. Para a comparação entre implementações, são geradas duas figuras por algoritmo, também em escala normal e logarítmica, com um subgráfico para cada tipo de entrada.

As três implementações são processadas pelo mesmo script de estatísticas e pelos mesmos scripts individuais de tabelas e gráficos localizados em `scripts/`, variando apenas o parâmetro que identifica `python`, `cpp` ou `pycpp`. Os scripts de tabelas e gráficos também utilizam a configuração do experimento para considerar somente os algoritmos e tipos de entrada selecionados. Isso mantém o procedimento de análise uniforme entre as três versões.

---

## 2.1 Ambiente utilizado nos testes

Os experimentos foram executados no ambiente de hardware e software descrito a seguir.

### Hardware

| Componente | Especificação |
|---|---|
| Notebook | Lenovo IdeaPad 3 |
| Processador | AMD Ryzen 7 5700U 1.8 GHz (8 núcleos / 16 threads) |
| Memória RAM | 20 GB DDR4 3200 MHz (18,7 GB utilizável) |
| Armazenamento | SSD Netac 2 TB SATA3 |

### Software

| Software | Versão |
|---|---|
| Sistema Operacional | Linux Mint 21.3 (Virginia) — baseado no Ubuntu 22.04 LTS |
| Python | 3.10.12 |
| nanobind | 3.1.0 |
| pandas | 2.3.3 |
| matplotlib | 3.10.9 |
| CMake | 3.22.1 |
| nlohmann-json3-dev | 3.10.5 |
| g++ | 11.4.0 |

Esse ambiente foi utilizado para a execução dos benchmarks apresentados no projeto.

---

## 3. Compilação e comparação

Para manter a comparação mais justa:

```text
Cpp   → compilado com -O3
PyCpp → código C++ compilado com -O3
```

O módulo PyCpp não utiliza LTO no experimento atual.

A versão C++ pura e a versão PyCpp utilizam a mesma implementação dos algoritmos.

A principal diferença é que, no PyCpp, existem custos adicionais de:

```text
Python
   ↓
binding nanobind
   ↓
conversão Python → C++
   ↓
algoritmo em C++
   ↓
conversão C++ → Python
```

Esses custos fazem parte da medição da versão PyCpp.

### 3.1 Observação sobre a medição da versão PyCpp

Na versão PyCpp, os dados são fornecidos ao módulo C++ a partir de uma lista Python. Durante a chamada, o nanobind realiza a conversão dessa lista para um `std::vector<int>`, utilizado pelo algoritmo em C++, e o resultado é posteriormente convertido novamente para uma estrutura Python.

Essas conversões fazem parte do tempo medido no experimento PyCpp. Portanto, essa versão não representa apenas o tempo de execução do algoritmo em C++, mas o custo da utilização de uma biblioteca C++ a partir de um programa Python, incluindo a comunicação e a conversão de dados entre as duas linguagens.

Optou-se por manter esse comportamento, pois o objetivo é avaliar o uso da implementação C++ por meio de uma interface Python em uma situação próxima à utilização real da biblioteca. A conversão dos dados não é realizada no C++ puro e, por isso, pode representar um custo adicional na versão PyCpp, especialmente para entradas maiores.

O benchmark em C++ utiliza `nlohmann/json` apenas para carregar `config/config.json`. A leitura da configuração ocorre antes das medições e, portanto, não faz parte do tempo cronometrado dos algoritmos.

---

## 4. Observação sobre reprodutibilidade

Para obter comparações mais consistentes:

- execute as três versões na mesma máquina;
- utilize os mesmos arquivos de entrada;
- evite executar aplicações pesadas durante os benchmarks;
- utilize as mesmas opções de compilação;
- mantenha a mesma seleção de algoritmos;
- mantenha a mesma quantidade de execuções;
- execute os benchmarks em condições semelhantes.

Os tempos absolutos podem variar entre computadores, mas a metodologia deve permanecer a mesma.

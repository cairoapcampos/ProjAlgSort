# Metodologia e ambiente de testes

## 1. Tipos e tamanhos das entradas

São utilizados quatro tipos de entrada:

- Crescente;
- Decrescente;
- Aleatória;
- Reversão de Bit.

Os tamanhos utilizados são:

- 2<sup>10</sup> = 1.024;
- 2<sup>12</sup> = 4.096;
- 2<sup>14</sup> = 16.384;
- 2<sup>15</sup> = 32.768.

As entradas crescente, decrescente e aleatória utilizam os valores inteiros de `1` até `n`. A entrada aleatória é embaralhada usando a semente `42`, definida em `config/config.json`. Esse número não tem significado especial no Python. Ele é apenas um valor inteiro escolhido para inicializar o gerador pseudoaleatório. Qualquer outro inteiro poderia ser usado. O importante é manter a semente fixa para reproduzir o mesmo embaralhamento nos experimentos realizados.

### Entrada Reversão de Bit

Reversão de Bit é uma regra para reorganizar uma sequência por inversão dos bits: ela não sorteia os valores. Para gerar a entrada, o programa percorre os índices começando em zero e, para cada índice, faz o seguinte:

1. Escreve o índice em binário usando sempre a mesma quantidade de bits. Os zeros à esquerda são mantidos.
2. Inverte a ordem desses bits.
3. Interpreta os bits invertidos como um número decimal. Depois soma `1` para adaptar o índice, que começa em zero, aos valores usados nos arquivos do projeto, que vão de `1` até `n`.

Por exemplo, o arquivo `reversao_bit_1024.csv` usa 10 bits para representar os índices de `0` a `1023`. A tabela acompanha os oito primeiros índices percorridos pelo gerador. Para o índice `1`, escreve-se `0000000001`; invertendo os bits, obtém-se `1000000000`, cujo valor decimal é `512`. Somando `1`, o valor gravado é `513`.

| Índice percorrido | Em binário (10 bits) | Bits invertidos | Decimal após inversão | Valor gravado (`decimal + 1`) |
|---:|:---:|:---:|---:|---:|
| 0 | `0000000000` | `0000000000` | 0 | 1 |
| 1 | `0000000001` | `1000000000` | 512 | 513 |
| 2 | `0000000010` | `0100000000` | 256 | 257 |
| 3 | `0000000011` | `1100000000` | 768 | 769 |
| 4 | `0000000100` | `0010000000` | 128 | 129 |
| 5 | `0000000101` | `1010000000` | 640 | 641 |
| 6 | `0000000110` | `0110000000` | 384 | 385 |
| 7 | `0000000111` | `1110000000` | 896 | 897 |

Portanto, os oito primeiros valores do arquivo são `[1, 513, 257, 769, 129, 641, 385, 897]`. O mesmo cálculo é aplicado aos demais índices e aos outros tamanhos configurados, usando a quantidade de bits necessária para cada tamanho.

Essa ordem pode parecer aleatória por não ser crescente nem decrescente, mas é totalmente determinada pelo cálculo: com o mesmo tamanho, a sequência será sempre igual. A semente `42` não participa dessa geração, pois ela é usada somente para embaralhar a entrada `aleatoria`.

O tamanho precisa ser uma potência de 2 para que todos os índices, escritos com a mesma quantidade de bits e invertidos, continuem no intervalo de `0` a `n - 1`. Assim, cada valor de `1` a `n` aparece exatamente uma vez. Os tamanhos atuais (`1024`, `4096`, `16384` e `32768`) atendem a esse requisito. Essa restrição é apenas da geração `reversao_bit`, os algoritmos de ordenação podem processar vetores de outros tamanhos.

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

Todos os tipos de entrada são carregados da mesma forma: os valores do arquivo CSV são lidos na ordem em que aparecem e armazenados em uma lista ou vetor. Antes de cada execução, o benchmark fornece ao algoritmo uma cópia dessa sequência, sem regenerar nem embaralhar os valores. Assim, `reversao_bit` (Reversão de Bit), crescente, decrescente e aleatória diferem pela ordem registrada no arquivo, não pelo processo de leitura.

A validação da ordenação é realizada depois da medição.

Assim, o tempo registrado corresponde apenas à execução do algoritmo ou, no caso do PyCpp, à chamada ao módulo C++ incluindo a passagem entre Python e C++.

Os tempos são armazenados em milissegundos.

O resumo de cada experimento contém:

- tempo médio de execução;
- desvio padrão amostral.

As tabelas utilizam essas duas estatísticas. Nos gráficos atuais, são representados apenas os tempos médios. O desvio padrão não é exibido nas curvas.

Para facilitar a análise, os resultados são apresentados sob duas perspectivas. Na primeira, cada tipo de implementação é analisada separadamente. As tabelas e os gráficos gerados comparam os algoritmos selecionados na configuração para cada tipo de entrada e tamanho. Nos gráficos, cada linha representa um algoritmo e cada subgráfico corresponde a um tipo de entrada.

Na segunda perspectiva, cada algoritmo é analisado separadamente. Nela, as tabelas e os gráficos gerados comparam as implementações Python, C++ e PyCpp para cada tipo de entrada e tamanho. Nesse caso, cada linha do gráfico representa uma implementação. Para ambas as perspectivas, são geradas versões dos gráficos em escala normal e logarítmica.

As três implementações são processadas pelo mesmo script de estatísticas e pelos mesmos scripts individuais de tabelas e gráficos localizados em `scripts/`, variando apenas o parâmetro que identifica `python`, `cpp` ou `pycpp`. Os scripts de tabelas e gráficos também utilizam a configuração do experimento para considerar somente os algoritmos e tipos de entrada selecionados. Isso mantém o procedimento de análise uniforme entre as três versões.

---

## 2.1 Ambiente utilizado nos testes

Os experimentos foram executados no ambiente de hardware e software descrito a seguir.

### Hardware

| Componente | Especificação |
|---|---|
| Notebook | Lenovo IdeaPad 3 |
| Processador | AMD Ryzen 7 5700U de 1.8 GHz (8 núcleos / 16 threads) |
| Memória RAM | 20 GB DDR4 3200 MHz (18,7 GB utilizável) |
| Armazenamento | SSD de 2 TB SATA3 |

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

# Metodologia e ambiente de testes

## 1. Tipos e tamanhos das entradas

São utilizados três tipos de entrada:

- crescente;
- decrescente;
- aleatória.

Os tamanhos utilizados são:

```text
100
1.000
10.000
100.000
```

As entradas aleatórias são geradas com semente fixa, garantindo reprodutibilidade.

Os tamanhos, os tipos de entrada e a semente utilizada na geração das entradas são definidos em:

```text
config/config.json
```

Os mesmos arquivos de entrada são utilizados pelas três versões do experimento.

---

## 2. Metodologia dos benchmarks

Para cada combinação de:

```text
linguagem × algoritmo × tipo de entrada × tamanho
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

O benchmark em C++ utiliza `nlohmann/json` apenas para carregar `config/config.json`. A leitura da configuração ocorre antes das medições e, portanto, não faz parte do tempo cronometrado dos algoritmos.

---

## 4. Observação sobre reprodutibilidade

Para obter comparações mais consistentes:

- execute as três versões na mesma máquina;
- utilize os mesmos arquivos de entrada;
- evite executar aplicações pesadas durante os benchmarks;
- utilize as mesmas opções de compilação;
- mantenha a mesma quantidade de execuções;
- execute os benchmarks em condições semelhantes.

Os tempos absolutos podem variar entre computadores, mas a metodologia deve permanecer a mesma.

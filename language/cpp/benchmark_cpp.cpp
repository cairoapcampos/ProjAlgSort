#include "sorting_algorithms.hpp"

#include <algorithm>
#include <chrono>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <nlohmann/json.hpp>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>


// ============================================================
// Tipos auxiliares
// ============================================================

using FuncaoOrdenacao =
    void (*)(
        std::vector<int>&,
        int
    );


struct Algoritmo {
    std::string nome;
    FuncaoOrdenacao funcao;
};


struct AlgoritmoDisponivel {
    std::string id;
    FuncaoOrdenacao funcao;
};


struct AlgoritmoConfigurado {
    std::string id;
    std::string nome;
};


struct Configuracao {
    std::vector<int> tamanhos;
    std::vector<std::string> tipos_entrada;
    std::vector<AlgoritmoConfigurado> algoritmos;
    int quantidade_execucoes;
};


// ============================================================
// Algoritmos disponíveis
// ============================================================

const std::vector<AlgoritmoDisponivel> algoritmos_disponiveis = {
    {"radix", radix_sort},
    {"heap", heap_sort},
    {"shell", shell_sort}
};


// ============================================================
// Carregamento da configuração
// ============================================================

Configuracao carregar_configuracao(
    const std::filesystem::path& nome_arquivo
) {
    std::ifstream arquivo(
        nome_arquivo
    );


    if (!arquivo.is_open()) {

        throw std::runtime_error(
            "Nao foi possivel abrir o arquivo de configuracao: " +
            nome_arquivo.string()
        );
    }


    nlohmann::json dados;

    arquivo >> dados;


    Configuracao configuracao;


    configuracao.tamanhos =
        dados["tamanhos"]
            .get<std::vector<int>>();


    configuracao.tipos_entrada =
        dados["tipos_entrada"]
            .get<std::vector<std::string>>();


    for (
        const nlohmann::json& algoritmo :
        dados["algoritmos"]
    ) {
        AlgoritmoConfigurado algoritmo_configurado;


        algoritmo_configurado.id =
            algoritmo["id"]
                .get<std::string>();


        algoritmo_configurado.nome =
            algoritmo["nome"]
                .get<std::string>();


        configuracao.algoritmos.push_back(
            algoritmo_configurado
        );
    }


    configuracao.quantidade_execucoes =
        dados["quantidade_execucoes"]
            .get<int>();


    return configuracao;
}


// ============================================================
// Seleção dos algoritmos
// ============================================================

std::vector<Algoritmo> selecionar_algoritmos(
    const Configuracao& configuracao
) {
    std::vector<Algoritmo> algoritmos;


    for (
        const AlgoritmoConfigurado& algoritmo_configurado :
        configuracao.algoritmos
    ) {
        bool encontrado =
            false;


        for (
            const AlgoritmoDisponivel& algoritmo_disponivel :
            algoritmos_disponiveis
        ) {
            if (
                algoritmo_configurado.id ==
                algoritmo_disponivel.id
            ) {
                algoritmos.push_back(
                    {
                        algoritmo_configurado.nome,
                        algoritmo_disponivel.funcao
                    }
                );


                encontrado =
                    true;


                break;
            }
        }


        if (!encontrado) {

            throw std::runtime_error(
                "Algoritmo nao disponivel no modulo C++: " +
                algoritmo_configurado.id +
                "_sort"
            );
        }
    }


    if (algoritmos.empty()) {

        throw std::runtime_error(
            "Nenhum algoritmo foi configurado para o experimento."
        );
    }


    return algoritmos;
}


// ============================================================
// Carregamento das entradas
// ============================================================

std::vector<int> carregar_entrada(
    const std::filesystem::path& nome_arquivo
) {
    std::vector<int> A;


    std::ifstream arquivo(
        nome_arquivo
    );


    if (!arquivo.is_open()) {

        throw std::runtime_error(
            "Nao foi possivel abrir o arquivo de entrada: " +
            nome_arquivo.string()
        );
    }


    int valor;


    while (arquivo >> valor) {

        A.push_back(
            valor
        );
    }


    return A;
}


// ============================================================
// Execução do experimento
// ============================================================

std::vector<std::pair<int, double>> executar_experimento(
    FuncaoOrdenacao algoritmo,
    const std::vector<int>& A_base,
    int quantidade_execucoes
) {
    int n =
        static_cast<int>(
            A_base.size()
        );


    std::vector<int> resultado_esperado =
        A_base;


    std::sort(
        resultado_esperado.begin(),
        resultado_esperado.end()
    );


    std::vector<std::pair<int, double>> tempos;


    // ========================================================
    // Aquecimento
    // ========================================================

    std::vector<int> A =
        A_base;


    algoritmo(
        A,
        n
    );


    if (A != resultado_esperado) {

        throw std::runtime_error(
            "Erro na ordenacao durante o aquecimento."
        );
    }


    // ========================================================
    // Execuções cronometradas
    // ========================================================

    for (
        int execucao = 1;
        execucao <= quantidade_execucoes;
        execucao++
    ) {
        // A cópia não faz parte da medição.
        A =
            A_base;


        auto inicio =
            std::chrono::steady_clock::now();


        algoritmo(
            A,
            n
        );


        auto fim =
            std::chrono::steady_clock::now();


        // A validação também fica fora da medição.
        if (A != resultado_esperado) {

            throw std::runtime_error(
                "O algoritmo produziu uma ordenacao incorreta."
            );
        }


        long long tempo_ns =
            std::chrono::duration_cast<
                std::chrono::nanoseconds
            >(
                fim - inicio
            ).count();


        double tempo_ms =
            tempo_ns / 1000000.0;


        tempos.push_back(
            std::make_pair(
                execucao,
                tempo_ms
            )
        );
    }


    return tempos;
}


// ============================================================
// Benchmark
// ============================================================

int main(
    int argc,
    char* argv[]
) {
    try {

        if (argc != 2) {

            throw std::runtime_error(
                "Informe o diretorio da rodada."
            );
        }


        // ====================================================
        // Diretórios do projeto
        // ====================================================

        std::filesystem::path caminho_executavel =
            std::filesystem::absolute(
                argv[0]
            ).lexically_normal();


        std::filesystem::path diretorio_cpp =
            caminho_executavel.parent_path();


        std::filesystem::path diretorio_projeto =
            diretorio_cpp
                .parent_path()
                .parent_path();


        std::filesystem::path diretorio_rodada =
            std::filesystem::absolute(
                argv[1]
            ).lexically_normal();


        std::filesystem::path diretorio_entradas =
            diretorio_rodada /
            "input";


        std::filesystem::path diretorio_resultados =
            diretorio_rodada /
            "results" /
            "benchmarks";


        // O arquivo principal de configuração continua sendo
        // utilizado normalmente pelo projeto.
        std::filesystem::path arquivo_config =
            diretorio_projeto /
            "config" /
            "config.json";


        // ====================================================
        // Leitura da configuração
        // ====================================================

        Configuracao configuracao =
            carregar_configuracao(
                arquivo_config
            );


        std::vector<Algoritmo> algoritmos =
            selecionar_algoritmos(
                configuracao
            );


        // ====================================================
        // Arquivo de resultados
        // ====================================================

        std::filesystem::create_directories(
            diretorio_resultados
        );


        std::filesystem::path arquivo_resultados =
            diretorio_resultados /
            "benchmark_results_cpp.csv";


        std::ofstream arquivo(
            arquivo_resultados
        );


        if (!arquivo.is_open()) {

            throw std::runtime_error(
                "Nao foi possivel criar o arquivo de resultados."
            );
        }


        arquivo << std::fixed
                << std::setprecision(6);


        arquivo
            << "algoritmo,"
            << "entrada,"
            << "n,"
            << "execucao,"
            << "tempo_ms\n";


        // ====================================================
        // Execução dos benchmarks
        // ====================================================

        for (
            const Algoritmo& algoritmo :
            algoritmos
        ) {
            for (
                const std::string& tipo_entrada :
                configuracao.tipos_entrada
            ) {
                for (
                    int n :
                    configuracao.tamanhos
                ) {
                    std::filesystem::path nome_arquivo =
                        diretorio_entradas /
                        (
                            tipo_entrada +
                            "_" +
                            std::to_string(n) +
                            ".csv"
                        );


                    std::vector<int> A_base =
                        carregar_entrada(
                            nome_arquivo
                        );


                    if (
                        static_cast<int>(
                            A_base.size()
                        ) != n
                    ) {
                        throw std::runtime_error(
                            "Quantidade incorreta de elementos no arquivo: " +
                            nome_arquivo.string()
                        );
                    }


                    std::cout
                        << algoritmo.nome
                        << " - "
                        << tipo_entrada
                        << " - "
                        << n
                        << "\n";


                    std::vector<std::pair<int, double>> tempos =
                        executar_experimento(
                            algoritmo.funcao,
                            A_base,
                            configuracao.quantidade_execucoes
                        );


                    for (
                        const std::pair<int, double>& resultado :
                        tempos
                    ) {
                        arquivo
                            << algoritmo.nome
                            << ","
                            << tipo_entrada
                            << ","
                            << n
                            << ","
                            << resultado.first
                            << ","
                            << resultado.second
                            << "\n";
                    }
                }
            }
        }


        arquivo.close();


        std::filesystem::path caminho_exibicao =
            diretorio_projeto.filename() /
            std::filesystem::relative(
                arquivo_resultados,
                diretorio_projeto
            );


        std::cout
            << "\n"
            << "Benchmark concluido."
            << "\n"
            << "Resultados salvos em: "
            << caminho_exibicao
            << "\n";


        return 0;
    }


    catch (
        const std::exception& erro
    ) {
        std::cerr
            << "Erro: "
            << erro.what()
            << "\n";


        return 1;
    }
}

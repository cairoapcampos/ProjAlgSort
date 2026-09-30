# Define a versão mínima do CMake necessária.
cmake_minimum_required(VERSION 3.15)


# Define o nome do projeto e informa que será usado C++.
project(sorting_algorithms_binding LANGUAGES CXX)


# Localiza a instalação do Python e os arquivos necessários
# para criar módulos de extensão Python.
find_package(
    Python
    COMPONENTS
        Interpreter
        Development.Module
    REQUIRED
)


# Localiza o nanobind instalado no ambiente Python.
find_package(
    nanobind
    CONFIG
    REQUIRED
)


# Cria o módulo Python "sorting_algorithms_binding".
#
# bindings.cpp contém a interface nanobind.
# ../cpp/sorting_algorithms.cpp contém as mesmas implementações
# utilizadas no benchmark C++ puro.
nanobind_add_module(
    sorting_algorithms_binding
    NOMINSIZE
    bindings.cpp
    ../cpp/sorting_algorithms.cpp
)


# Permite que bindings.cpp encontre algoritmos.hpp.
target_include_directories(
    sorting_algorithms_binding
    PRIVATE
    ../cpp
)


# Define o padrão da linguagem C++.
set_target_properties(
    sorting_algorithms_binding
    PROPERTIES
        CXX_STANDARD 17
        CXX_STANDARD_REQUIRED YES
)


# Salva a biblioteca compilada diretamente nesta pasta.
set_target_properties(
    sorting_algorithms_binding
    PROPERTIES
        LIBRARY_OUTPUT_DIRECTORY
        "${CMAKE_CURRENT_SOURCE_DIR}"
)


# Aplica -O3 quando o compilador utilizado for o GCC.
if(CMAKE_CXX_COMPILER_ID STREQUAL "GNU")

    target_compile_options(
        sorting_algorithms_binding
        PRIVATE
        -O3
    )

endif()

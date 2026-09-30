#include <nanobind/nanobind.h>
#include <nanobind/stl/vector.h>

#include <vector>

#include "sorting_algorithms.hpp"


namespace nb = nanobind;


// ============================================================
// Funções de interface entre Python e C++
// ============================================================

std::vector<int> radix_sort_pycpp(
    std::vector<int> A
) {
    int n =
        static_cast<int>(
            A.size()
        );


    radix_sort(
        A,
        n
    );


    return A;
}


std::vector<int> heap_sort_pycpp(
    std::vector<int> A
) {
    int n =
        static_cast<int>(
            A.size()
        );


    heap_sort(
        A,
        n
    );


    return A;
}


std::vector<int> shell_sort_pycpp(
    std::vector<int> A
) {
    int n =
        static_cast<int>(
            A.size()
        );


    shell_sort(
        A,
        n
    );


    return A;
}


// ============================================================
// Módulo Python
// ============================================================

NB_MODULE(sorting_algorithms_binding, m)
{
    m.doc() =
        "Algoritmos de ordenacao implementados em C++ e "
        "disponibilizados ao Python por meio do nanobind";


    m.def(
        "radix_sort",
        &radix_sort_pycpp
    );


    m.def(
        "heap_sort",
        &heap_sort_pycpp
    );


    m.def(
        "shell_sort",
        &shell_sort_pycpp
    );
}

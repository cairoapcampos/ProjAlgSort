#ifndef ALGORITMOS_HPP
#define ALGORITMOS_HPP

#include <vector>


// ============================================================
// Radix Sort
// ============================================================

void counting_sort(
    std::vector<int>& A,
    int n,
    int exp
);

void radix_sort(
    std::vector<int>& A,
    int n
);


// ============================================================
// Heap Sort
// ============================================================

void heapify(
    std::vector<int>& A,
    int n,
    int i
);

void heap_sort(
    std::vector<int>& A,
    int n
);


// ============================================================
// Shell Sort
// ============================================================

void shell_sort(
    std::vector<int>& A,
    int n
);


#endif

#include "sorting_algorithms.hpp"

#include <utility>
#include <vector>


// ============================================================
// Radix Sort
// ============================================================

void counting_sort(
    std::vector<int>& A,
    int n,
    int exp
) {
    std::vector<int> saida(n);

    std::vector<int> contagem(
        10,
        0
    );


    for (int i = 0; i < n; i++) {

        int digito = (
            A[i] / exp
        ) % 10;

        contagem[digito]++;
    }


    for (int i = 1; i < 10; i++) {

        contagem[i] =
            contagem[i] +
            contagem[i - 1];
    }


    int i = n - 1;


    while (i >= 0) {

        int digito = (
            A[i] / exp
        ) % 10;

        int posicao =
            contagem[digito] - 1;


        saida[posicao] =
            A[i];

        contagem[digito]--;


        i--;
    }


    for (int i = 0; i < n; i++) {

        A[i] =
            saida[i];
    }
}


// Assume que todos os valores em A sao inteiros nao negativos.
void radix_sort(
    std::vector<int>& A,
    int n
) {
    if (n <= 1) {
        return;
    }


    int maior =
        A[0];


    for (int i = 1; i < n; i++) {

        if (A[i] > maior) {

            maior =
                A[i];
        }
    }


    int exp = 1;


    while (maior / exp > 0) {

        counting_sort(
            A,
            n,
            exp
        );


        exp *= 10;
    }
}


// ============================================================
// Heap Sort
// ============================================================

void heapify(
    std::vector<int>& A,
    int n,
    int i
) {
    int maior =
        i;


    int esquerda =
        2 * i + 1;

    int direita =
        2 * i + 2;


    if (
        esquerda < n &&
        A[esquerda] > A[maior]
    ) {
        maior =
            esquerda;
    }


    if (
        direita < n &&
        A[direita] > A[maior]
    ) {
        maior =
            direita;
    }


    if (maior != i) {

        std::swap(
            A[i],
            A[maior]
        );


        heapify(
            A,
            n,
            maior
        );
    }
}


void heap_sort(
    std::vector<int>& A,
    int n
) {
    for (
        int i = n / 2 - 1;
        i >= 0;
        i--
    ) {
        heapify(
            A,
            n,
            i
        );
    }


    for (
        int i = n - 1;
        i > 0;
        i--
    ) {
        std::swap(
            A[0],
            A[i]
        );


        heapify(
            A,
            i,
            0
        );
    }
}


// ============================================================
// Shell Sort
// ============================================================

void shell_sort(
    std::vector<int>& A,
    int n
) {
    int gap =
        n / 2;


    while (gap > 0) {

        for (
            int i = gap;
            i < n;
            i++
        ) {
            int valor =
                A[i];

            int j =
                i;


            while (
                j >= gap &&
                A[j - gap] > valor
            ) {
                A[j] =
                    A[j - gap];

                j -=
                    gap;
            }


            A[j] =
                valor;
        }


        gap /=
            2;
    }
}

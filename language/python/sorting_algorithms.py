# ============================================================
# Radix Sort
# ============================================================

def counting_sort(A, n, exp):
    saida = [0] * n
    contagem = [0] * 10

    for i in range(n):
        digito = (A[i] // exp) % 10
        contagem[digito] += 1

    for i in range(1, 10):
        contagem[i] += contagem[i - 1]

    i = n - 1

    while i >= 0:
        digito = (A[i] // exp) % 10
        posicao = contagem[digito] - 1

        saida[posicao] = A[i]
        contagem[digito] -= 1

        i -= 1

    for i in range(n):
        A[i] = saida[i]


# Assume que todos os valores em A sao inteiros não negativos.
def radix_sort(A, n):
    if n <= 1:
        return

    maior = A[0]

    for i in range(1, n):
        if A[i] > maior:
            maior = A[i]

    exp = 1

    while maior // exp > 0:
        counting_sort(A, n, exp)
        exp *= 10


# ============================================================
# Heap Sort
# ============================================================

def heapify(A, n, i):
    maior = i

    esquerda = 2 * i + 1
    direita = 2 * i + 2

    if esquerda < n and A[esquerda] > A[maior]:
        maior = esquerda

    if direita < n and A[direita] > A[maior]:
        maior = direita

    if maior != i:
        A[i], A[maior] = A[maior], A[i]

        heapify(A, n, maior)


def heap_sort(A, n):
    for i in range(n // 2 - 1, -1, -1):
        heapify(A, n, i)

    for i in range(n - 1, 0, -1):
        A[0], A[i] = A[i], A[0]

        heapify(A, i, 0)


# ============================================================
# Shell Sort
# ============================================================

def shell_sort(A, n):
    gap = n // 2

    while gap > 0:

        for i in range(gap, n):
            valor = A[i]
            j = i

            while j >= gap and A[j - gap] > valor:
                A[j] = A[j - gap]
                j -= gap

            A[j] = valor

        gap //= 2

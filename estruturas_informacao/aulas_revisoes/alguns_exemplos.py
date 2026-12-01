
def inversao_sequencia(S):
    n = len(S)
    fim = n // 2

    print("Inversão de uma sequência")
    print("Para o valor de entrada n, o algoritmo troca S[i] por S[n - 1 - i]")

    for i in range(fim):
        print(f"i = {i} => troca S[{i}] por S[{n}-1-{i}] -> (S[{n - 1 - i}])")
        temp = S[i]
        S[i] = S[n-1-i]
        S[n - 1 - i] = temp
    return S

# S = list(range(10))
# inversao_sequencia(S)

def soma_matrizes(A, B):
    n = len(A)

    C = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            C[i][j] = A[i][j] + B[i][j]
    return C

# A = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# B = [
#     [9, 8, 7],
#     [6, 5, 4],
#     [3, 2, 1]
# ]

# C = soma_matrizes(A, B)
# print(C)

def produto_matrizes(A, B):
    n = len(A)
    D = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            D[i][j] = 0
            for k in range(n):
                D[i][j] = D[i][j] + A[i][k] * B[k][j]
    return D

# A = [
#     [1, 2],
#     [3, 4]
# ]

# B = [
#     [5, 6],
#     [7, 8]
# ]

# D = produto_matrizes(A, B)
# print(D)
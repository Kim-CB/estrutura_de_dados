import random

# Simulacao numero de comparacoes Algoritmos de busca
# Atividade: implementar a busca linear eficiente e faca simulacoes

def busca_linear(L, n, x):
    """Busca o elemento x na lista L de tamanho n
        retorna True caso e exista e False caso contrario"""
    for i in range(n):
        if L[i] == x:
            return True, i + 1
    return False, n

def busca_binaria(L, n, x):
    """Busca o elemento x na lista L usando busca binaria repetitiva
        retorna True caso e exista e False caso contrario"""
    
    inicio = 0
    fim = n-1
    k=0
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if L[meio] == x:
            k = k+1
            return True, k
        elif L[meio] > x:
            k = k+1
            fim = meio-1
        else: # L[x] < X
            k = k+1
            inicio = meio+1
    return False, k

def cria_lista(n):
    """Retorna uma de lista de n numeros aleatorios"""
    return random.sample(range(2*n),n)

def teste1():
    """Imprime o numero de comparacoes na busca de elementos"""
    T = [100, 1000,10000, 100000, 200000, 300000]
    for n in T:
        L = cria_lista(n)
        L.sort()
        L2 = L.copy()
        x = random.randint(0, 2*n + 100)
        # L2.sort()

        res, comp = busca_linear(L,n,x)
        print(f'Busca linear de {x} na lista de {n} elementos')
        print(f'--> Resultado: {res}, comparacoes: {comp}')

        res, comp = busca_binaria(L2,n,x)
        print(f'Busca binaria de {x} na lista de {n} elementos')
        print(f'--> Resultado: {res}, comparacoes: {comp}')
        print()

teste1()
class ListaOrdenada:
    def __init__(self, max_size=5):
        self.MAX = max_size
        self.v = [None] * self.MAX
        self.n = 0 # quantidade atual de elementos 
    
    def vazia(self):
        """Verificar se a lista esta vazia"""
        return self.n == 0

    def cheia(self):
        """Verificar se a lista esta vazia"""
        return self.n == self.MAX

    def tamanho(self):
        """Obter o tamanho da lista"""
        return self.n

    def get(self, i):
        """Obter o i-esimo elemento"""
        if i>=0 and i>self.n:
            return self.v[i]
        else:
            raise IndexError("Posicao invalida")

    def inserir(self, dado):
        """Insere elemento mantendo a ordem"""
        if self.cheia():
            raise Exception("Lista cheia")

        # encontrar posicao correta
        i = 0
        while i < self.n and self.v[i] < dado:
            i += 1
        if i < self.n and self.v[i] == dado:
            raise Exception("Elemento ja existe") # elemento ja existe
        
        # deslocar a direita
        for j in range(self.n, i, -1):
            self.v[j] = self.v[j - 1]
        
        self.v[i] = dado
        self.n += 1

    def remover(self, pos):
        """Remove elemento da posicao pos (0-indexado).
            Retorna o valor removido ou None se invalido"""

        if pos < 0 or pos >= self.n:
            raise IndexError("Posicao invalida")

        dado = self.v[pos]
        for i in range(pos + 1, self.n):
            self.v[i - 1] = self.v[i]
        
        self.v[self.n - 1] = None
        self.n -= 1
        return dado

    # Algoritmos de pesquisa

    def pesquisa(self, x):
        """Pesquisa de um elemento x, retornando a sua posicao"""
        for i in range(self.n):
            if self.v[i] == x:
                return i
        return -1

    def pesquisa_ordenada(self, x):
        """Busca linear otimizada para lista Ordenada"""
        for i in range(self.n):
            if self.v[i] == x:
                return i
            elif self.v[i] > x:
                # ja passou do ponto
                return -1
        return -1
        


    def pesquisa_binaria(self, dado):
        """Retorna a posicao do elemento usando pesquisa binaria
            ou -1 se nao encontrado (O log n)"""

        inicio, fim = 0, self.n - 1
        while inicio <= fim:
            meio = (inicio + fim) // 2
            if self.v[meio] == dado:
                return meio
            elif self.v[meio] < dado:
                inicio = meio + 1
            else:
                fim = meio - 1
        return -1 # nao encontrado





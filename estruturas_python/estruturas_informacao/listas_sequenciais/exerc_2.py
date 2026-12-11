class ListaSequencial:
    def __init__(self, max_size=100):
        "Cria uma lista vazia"
        self.max_size = max_size
        self.v = [None] * max_size
        self.n = 0

    def vazia(self):
        """Verificar se a lista está vazia"""
        return self.n == 0

    def cheia(self):
        """Verificar se a lista está cheia"""
        return self.n == self.max_size

    def tamanho(self):
        """Obter o tamanho da lista"""
        return self.n

    def insere_inicio(self, valor):
        """Insere o elemento no inicio da lista"""
        if self.cheia():
            raise Exception("Lista cheia")
        # desloca os elementos à direita
        for i in range(self.n, 0, -1):
            self.v[i] = self.v[i-1]

        # inserindo o elemento
        self.v[0] = valor
        self.n += 1

    def insere_fim(self, valor):
        """Insere o elemento no inicio da lista"""
        if self.cheia():
            raise Exception("Lista cheia")
        # desloca os elementos à esquerda
        for i in range(self.n, self.n, -1):
            self.v[i] = self.v[i-1]

        # inserindo o elemento
        self.v[self.n] = valor
        self.n += 1

    def remove_inicio(self):
        "Remove o elemento da posição inicial"
        if self.vazia():
            raise IndexError("Lista Vazia")
        valor = self.v[0]
        # desloca elementos a esquerda
        for i in range(0, self.n-1):
            self.v[i] = self.v[i+1]

        self.v[self.n-1] = None
        self.n -= 1
        return valor        

    def remove_fim(self):
        "Remove o elemento da posição final"
        if self.vazia():
            raise IndexError("Lista Vazia")
        valor = self.v[self.n]
        # desloca elementos a esquerda
        for i in range(self.n, self.n-1):
            self.v[i] = self.v[i+1]

        self.v[self.n-1] = None
        self.n -= 1
        return valor      

    def resize(self):
        """Dobra o tamanho da lista"""
        nova_cap = max(1, 2*self.max_size)
        b = [None] * nova_cap
        b[:self.n] = self.v[:self.n]
        self.v = b
        self.max_size = nova_cap
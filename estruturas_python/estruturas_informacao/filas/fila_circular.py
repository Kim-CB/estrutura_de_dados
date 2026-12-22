class Fila:
    """Implementação de uma fila circular usando listas sequenciais"""
    def __init__(self, max_size=100):
        """Cria uma lista vazia"""
        self.max_size = max_size
        self.v = [None] * max_size # vetor fixo
        self.inicio = 0 # índice do inicio da fila 
        self.final = -1 # índice do fim da fila
        self.n  = 0; # número de elementos das fila

    def vazia(self):
        """Verificar se a fila está vazia"""
        return self.n == 0
    
    def cheia(self):
        """Verificar se a fila está cheia"""
        return self.n == self.max_size
    
    def enqueue(self, valor):
        """Insere um elemento no final da fila"""
        if self.cheia():
            raise Exception("Fila cheia")
        
        # atualizar final e insere elemento
        self.n += 1
        self.final = (self.final + 1) % self.max_size
        self.v[self.final] = valor

    def dequeue(self):
        """Retira um elemento no início da fila"""
        if self.vazia():
            raise Exception("Fila vazia")
        
        # Retorna inicio e atualiza
        valor = self.v[self.inicio]
        self.n -= 1
        self.inicio = (self.inicio + 1) % self.max_size
        return valor
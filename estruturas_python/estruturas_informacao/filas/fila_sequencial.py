class Fila:
    def __init__(self, max_size=100):
        """Cria uma lista vazia"""
        self.max_size = max_size
        self.v = [None] * max_size # vetor fixo
        self.inicio = 0 # indice do inicio da fila
        self.final = -1 # indice do fim da fila
    
    def vazia(self):
        """Verificar se a fila esta vazia"""
        return self.inicio > self.final
    
    def cheia(self):
        """Verificar se a fila está cheia"""
        return self.final == self.max_size-1

    def enqueue(self, valor):
        """Insere um elemento no final da fila"""
        if self.cheia():
            raise Exception("Fila cheia")
        
        # atualizar o final e inserir elemento
        self.final += 1
        self.v[self.final] = valor
        
    def peek(self):
        """Retorna o primeiro elemento da fila sem retirá-lo"""
        if self.vazia():
            raise Exception("Fila vazia")
        return self.v[self.inicio]
    
    def dequeue(self):
        """Retira um elemento do inicio da fila"""
        if self.vazia():
            raise Exception("Fila vazia")
        # Retornar ínicio e atualizar
        valor = self.v[self.inicio]
        self.v[self.inicio] = None
        self.inicio += 1
        return valor
    
    def dequeue_v2(self):
        """Retira um elemento do início da fila"""
        if self.vazia():
            raise Exception("Fila vazia")
        # Retornar ínicio e atualizar
        valor = self.v[self.inicio]
        self.v[self.inicio] = None
        self.inicio += 1

        if self.vazia():
            self.inicio = 0
            self.final = -1
        return valor
    
    # feito por mim para o exercico
    def exibir(self):
        curr = self.inicio
        tmp = self.v[curr]
        elementos = []
        while tmp is not None:
            elementos.append(tmp)
            curr += 1
            tmp = self.v[curr]
        return elementos
class Pilha:
    """Implementacao de uma pilha usando listas sequenciais"""
    def __init__(self, max_size=100):
        """Cria uma lista vazia"""
        self.max_size = max_size
        self.v = [None] * max_size # vetor fixo
        self.topo = -1 # indice do topo da pilha
    
    def vazia(self):
        """Verificar se a pilha esta vazia"""
        return self.topo == -1

    def cheia(self):
        """Verificar se a pilha esta cheia"""
        return self.topo == self.max_size-1
    
    def peek(self):
        """Retorna o elemento do topo da pilha sem retira-lo"""
        if self.vazia():
            raise Exception("Pilha vazia")
        # Retorna o topo
        valor = self.v[self.topo]
        return valor
    
    def push(self, valor):
        """Empilha um elemento no topo da pilha
            Insercao de um elemento"""
        if self.cheia():
            raise Exception("Pilha esta cheia")
        
        # Atualizar topo e inserir elemento
        self.topo += 1
        self.v[self.topo] = valor

    def pop(self):
        """Desempilha um elemento da pilha"""
        if self.vazia():
            raise Exception("Pilha esta vazia")
        
        # Retorna topo e atualiza
        valor = self.v[self.topo]
        self.v[self.topo] = None
        self.topo -= 1
        return valor
class No:
    def __init__(self, dado):
        self.dado = dado
        self.prox = None

class Pilha:
    def __init__(self):
        """Criar pilha vazia"""
        self.topo = None

    def vazia(self):
        """Verifica se a pilha esta vazia"""
        return self.topo is None
    
    def cheia(self):
        """Limitado pela capacidade da memoria"""
        try:
            _ = No(0)
            return False
        except MemoryError:
            return True
    
    def peek(self):
        """Retorna o elemento do topo da pilha sem retira-lo - Complexidade O(1)"""
        if self.vazia():
            return None
        
        # Retornar o topo
        p = self.topo
        return p.dado
    
    def push(self, valor):
        """Empilha um elemento no topo da pilha - Complexidade O(1)"""
        # Cria um novo no 
        novo = No(valor)
        # Aponta novo no para cabeca da lista
        novo.prox = self.topo
        # Atualiza a cabeca da lista
        self.topo = novo
    
    def pop(self):
        """Desempilha um elemento da pilha - Complexidade O(1)"""
        if self.vazia():
            return None

        # Retornar topo
        aux = self.topo
        valor = aux.dado
        self.topo = aux.prox
        return valor

    # Fiz eu mesmo
    def exibir(self):
        """Exibir os elementos da pilha dinamica"""
        p = self.topo
        elem = []
        while p is not None:
            elem.append(p.dado)
            p = p.prox
        return elem
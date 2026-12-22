class No:
    def __init__(self,dado):
        self.dado = dado
        self.prox = None
    
class Fila:
    """Implementação de uma fila usando listas encadeadas"""
    def __init__(self):
        """Cria uma lista vazia"""
        self.inicio = None # referencia para o primeiro elemento da fila
        self.final = None # referencia para o ultimo elemento da fila
    
    def vazia(self):
        """Verificar se a fila está vazia"""
        return self.inicio == None and self.final == None
    
    def cheia(self):
        """Limitado pela capacidade da memória"""
        try:
            _ = No(0)
            return False
        except MemoryError:
            return True
    
    def enqueue(self, valor):
        """Insere um elemento no final da fila"""
        if self.cheia():
            raise Exception("Fila cheia")
        
        # Atualiza final e insere elemento
        novo = No(valor)
        if self.vazia():
            self.inicio = novo
        else:
            self.final.prox = novo
        self.final = novo

    def dequeue(self):
        """Retira um elemento do início da fila"""
        if self.vazia():
            raise Exception("Fila vazia")
        
        # retorna inicio e atualiza 
        valor = self.inicio.dado
        if self.inicio == self.final:
            self.final = None
        
        aux = self.inicio
        self.inicio = self.inicio.prox
        aux = None
        return valor
    
    def exibir(self):
        """Exibe a lista encadeada"""
        p = self.inicio
        elementos = []
        while p is not None:
            elementos.append(p.dado)
            p = p.prox
        return elementos

    def peek(self):
        return self.inicio.dado
        
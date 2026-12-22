class No:
    def __init__(self, dado):
        self.dado = dado
        self.ant = None
        self.prox = None

class ListaDuplamenteEncadeada:
    def __init__(self):
        """Cria uma lista vazia"""
        self.head = None
        self.tail = None
        self.n = 0

    def insere_inicio(self, dado):
        """Insere elemento no inicio"""
        novo = No(dado)
        if self.n == 0:
            self.head = novo
            self.tail = novo
            self.n +=1
        else:
            novo.prox = self.head
            self.head.ant = novo
            self.head = novo
            self.n += 1
    
    def insere_fim(self, dado):
        """Insere elemento no final"""
        novo = No(dado)
        if self.n == 0:
            self.head = novo
            self.tail = novo
        else:
            novo.ant = self.tail
            self.tail.prox = novo
            self.tail = novo

    # Exercicio

    def exibir(self):
        """Exibe a lista"""
        p = self.head
        elementos = []
        while p is not None:
            elementos.append(p.dado)
            p = p.prox
        return elementos
    
    def pesquisa(self,dado):
        temp = self.head
        achou = False
        while temp.prox != None and not achou:
            if temp.dado == dado:
                achou = True
            else:
                temp = temp.prox
        return self.n-2

    def remove_inicio(self):
        if self.n == 0:
            return print("A lista está vazia.")
        else:
            self.head = self.head.prox

    def remove_fim(self):
        if self.n == 0:
            return print("A lista está vazia.")
        else:
            self.tail = self.tail.ant
            self.tail.prox = None
    
    # resolve tanto inicio quanto fim, mas qualquer elemento O(n)
    def remove(self, dado):
        atual = self.head
        while atual is not None and atual.dado != dado:
            atual = atual.prox
        
        if atual is None:
            raise ValueError(f"{dado} não está na lista.")
        
        if atual.ant is None:
            self.head = atual.prox
        else:
            atual.ant.prox = atual.prox
        
        if atual.prox is None:
            self.tail = atual.ant
        else:
            atual.prox.ant = atual.ant
        
        self.n -= 1
        removido = atual.dado
        atual.ant = None
        atual.prox = None
        return removido

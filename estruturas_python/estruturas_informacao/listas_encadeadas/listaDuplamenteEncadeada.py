class No:
    def __init__(self,dado, antecessor, sucessor):
        self.dado = dado
        self.ant = antecessor
        self.prox  = sucessor

class ListaDuplamenteEncadeada:
    def __init__(self):
        """Criar lista vazia"""
        self.head = No(None, None, None)
        self.tail = No(None, None, None)
        # tail e no final
        self.head.prox = self.tail
        # head e no inicio
        self.tail.ant = self.head
        self.n = 0

    def vazia(self):
        """Verificar se a lista esta vazia"""
        return self.n == 0

    def cheia(self):
        """Limitado pela capacidade de memoria"""
        try:
            _ = No(0)
        except MemoryError:
            return True

    def tamanho(self):
        """Retorna o numero de elementos da lista"""
        return self.n

    def _insere(self, valor, antecessor, sucessor):
        """Metodo privado que remove um no intermediario da lista"""
        novo = No(valor, antecessor, sucessor)
        antecessor.prox = novo
        sucessor.ant = novo
        self.n += 1

    def insere_inicio(self, valor):
        """Insere elemento no inicio"""
        self._insere(valor, self.head, self.head.prox)

    def insere_fim(self, valor):
        """Insere elemento no inicio"""
        self._insere(valor, self.tail.ant, self.tail)

    def _remove(self, no):
        """Metodo privado que remove um no intermediario na lista"""
        antecessor = no.ant
        sucessor = no.prox
        antecessor.prox = sucessor
        sucessor.ant = antecessor
        self.n -= 1
        # armazena o elemento removido
        valor = no.dado
        no.ant = None
        no.prox = None
        no.dado = None
        return valor

    def remove_inicio(self):
        """Remove elemento no inicio"""
        if self.vazia():
            raise Exception('Lista esta vazia!')
        return self._remove(self.head.prox)

    def remove_fim(self):
        """Remove o elemento no fim"""
        if self.vazia():
            raise Exception('Lista esta vazia!')
        return self._remove(self.tail.ant)

    def exibir(self):
        """Exibe a lista duplamente encadeada"""
        p = self.head
        elementos = []
        while p is not None:
            elementos.append(p.dado)
            p = p.prox
        return elementos
    
    # Exercicio pedido em aula
    def pesquisa(self, dado):
        """Pesquisa posicao dos dados"""
        temp = self.head
        achou = False

        while temp.prox != None and not achou:
            if temp.dado == dado:
                achou =  True
            else:
                temp = temp.prox
        return (f"Posição do número {dado} é {self.n-2}")
    
    def remove(self, dado):
        """Percorre a lista e remove o dado pedido"""
        temp = self.head.prox

        while temp is not self.tail:
            if temp.dado == dado:
                return self._remove(temp)
            temp = temp.prox
        
        raise ValueError(f"Número {dado} não encontrado")
                
        


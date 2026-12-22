class No(self):
    def __init__(self,dado):
        self.dado = dado
        self.prox = None

class ListaEncadeadaOrdenada:
    def __init__(self):
        """Cria uma lista vazia"""
        self.head = None
    
    def vazia(self):
        """Verifica se lista esta vazia"""
        return self.head is None

    def cheia(self):
        """Limitado pela capacidade de memoria"""
        try:
            _ = No(0)
            return False
        except MemoryError:
            return True

    def pesquisa(self, valor):
        """Retorna a True se o elemento o existe e False caso contrario"""
        # Inicia na cabeca da lista
        temp = self.head
        achou = False
        stop = False
        # Enquanto nao atingir o final da lista e nao encontrou e nao parou
        while temp != None and not achou and not stop:
            # Se no atual e o elemento, encontrou
            if temp.dado == valor:
                achou = True
            else:
                # Senao, se o elemento atual e o maior que o valor buscado, pare
                if temp.dado > valor:
                    stop = True
                else:
                    # Caso contrario, vai para o proximo 
                    temp = temp.prox
        return achou
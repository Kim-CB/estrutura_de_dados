class No:
    def __init__(self, dado):
        self.dado = dado
        self.prox = None

class ListaEncadeada:
    def __init__(self):
        """Cria uma lista vazia"""
        self.head = None

    def vazia(self):
        """Verificar se a lista esta vazia"""
        return self.head is None

    def cheia(self):
        """ Limitado pela capacidade de memoria """
        try:
            _ = No(0)
            return False
        except MemoryError:
            return True
        
    def insere_inicio(self, valor):
        """ Insere na cabeca da lista """
        # Criamos um novo no
        novo = No(valor)
        # O novo no aponta para a cabeca da lista
        novo.prox = self.head
        # atualizar a cabeca da lista
        self.head = novo

    def insere_fim(self, valor):
        """Insere na calda da Lista"""
        # Criamos um novo no
        novo = No(valor)
        # Criamos uma variavel temporal para percorrer a lista
        temp = self.head
        # percorre a lista
        while temp.prox != None:
            temp = temp.prox
        # temp aponta para o novo
        temp.prox = novo


    # Exercicio pedido em sala
    
    def insere(self, valor, pos):
        novo = No(valor)

        temp = self.head
        count = 0

        while count != pos-1 and temp.prox != None:
            count += 1
            temp = temp.prox
        # Atualiza os ponteiros
        novo.prox = temp.prox
        temp.prox = novo



    def pesquisa(self, valor):
        """Retorna True se o elemento existe e False caso contrario"""
        # Criamos uma variavel temperal para percorrer a lista
        temp = self.head
        # criamos uma variavel de controle
        achou = False

        while temp != None and not achou:
            # verificar se elemento corrente e o procurado
            if temp.dado == valor:
                achou = True
            else: # temp aponta para o proximo
                temp = temp.prox
        return achou
    
    def remover(self, valor):
        """Remove um elemento da lista"""
        # Criamos variáveis temporais para percorrer a lista
        atual = self.head
        anterior = None
        
        # criamos uma variável de controle
        achou = False
        # procura o elemento a remover
        while not achou:
            if atual.dado == valor:
                achou = True
            else:
                anterior = atual
                atual = atual.prox
        # Se o nó a ser removido for o primeiro da lista
        if anterior == None:
            self.head = atual.prox
        else: #caso não seja o primeiro, faz a ponte
            anterior.prox = atual.prox

        #remove o nó atual
        atual.prox = None
    

        
        
    def exibir(self):
        """"Exibe os elementos da lista encadeada"""
        p = self.head
        elementos = []
        while p is not None:
            elementos.append(p.dado)
            p = p.prox
        return elementos


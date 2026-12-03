class ListaSequencial:
    def __init__(self, max_size= 100):
        """Cria uma lista vazia"""
        self.max_size = max_size
        self.v = [None] * max_size # vetor fixo
        self.n = 0 # quantidade de elementos

    def vazia(self):
        """Verificar se a lista está vazia"""
        return self.n == 0

    def cheia(self):
        """Verificar se a lista está cheia"""
        return self.n == self.max_size

    def tamanho(self):
        """Obter o tamanho da lista"""
        return self.n

    def get(self,i):
        """Obter o i-ésimo elemento"""
        if i>=0 and i< self.n:
            return self.v[i]
        else:
            raise IndexError("Posição inválida")

    def pesquisa(self, x):
        """Pesquisar um dado elemento x, retornando a sua posição"""
        for i in range(self.n):
            if self.v[i] == x:
                return i
        return -1 # não encontrado


    def insere(self, pos, valor):
        """Inserir elemento na posição pos"""
        if self.cheia():
            raise Exception("Lista cheia")  # noqa: TRY002
        if pos<0 or pos>=self.n+1:
            raise IndexError("Posição inválida",pos)

        # deslocar elementos à direita
        for i in range(self.n, pos, -1):
            self.v[i] = self.v[i-1]

        # inserir elemento
        self.v[pos] = valor
        self.n += 1


    def remove(self, pos):
        """Remover elemento da posição pos"""
        if self.vazia():
            raise IndexError("Lista Vazia")
        if pos < 0 or pos > self.n:
            raise IndexError("Posição inválida", pos)

        valor = self.v[pos]
        # deslocar elementos a esquerda
        for i in range(pos, self.n-1):
            self.v[i] = self.v[i+1]

        self.v[self.n-1] = None
        self.n -= 1
        return valor
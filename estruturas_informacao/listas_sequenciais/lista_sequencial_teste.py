from lista_sequencial import ListaSequencial

# Teste
lista =  ListaSequencial(10)

lista.insere(0, 10)
lista.insere(1, 20)
lista.insere(2, 30)
lista.insere(3, 40)
print("Lista: ", lista.v)

for i in range(lista.n):
    print("Lista:", lista.v[i])

print("Retorna na posição 2:", lista.get(2))
print("Pesquisar 30:", lista.pesquisa(30))

lista.insere(2, 15)
print("Lista após a inserção:", lista.v)

lista.remove(3)
print("Lista após a remoção:", lista.v)
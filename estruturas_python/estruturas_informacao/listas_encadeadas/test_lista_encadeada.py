from listaEncadeada import ListaEncadeada

lista = ListaEncadeada()
print(lista.exibir())

lista.insere_inicio(10)
lista.insere_inicio(20)
lista.insere_inicio(15)
lista.insere_inicio(30)
lista.insere_inicio(27)
lista.insere_fim(80)
print(lista.exibir())

lista.insere(18,3)
print(lista.exibir())

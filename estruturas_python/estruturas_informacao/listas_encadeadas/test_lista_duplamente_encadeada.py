from listaDuplamenteEncadeada import ListaDuplamenteEncadeada

lista = ListaDuplamenteEncadeada()

print(lista.exibir())

lista.insere_inicio(27)
lista.insere_inicio(30)
lista.insere_inicio(15)
lista.insere_fim(5)

print(lista.exibir())
print(lista.pesquisa(27))
print(lista.remove(27))
print(lista.exibir())
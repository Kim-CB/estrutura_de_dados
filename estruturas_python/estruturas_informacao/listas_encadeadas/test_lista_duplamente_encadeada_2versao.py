from listaDuplamenteEncadeada_2versao import ListaDuplamenteEncadeada

lista = ListaDuplamenteEncadeada()

print(lista.exibir())

lista.insere_inicio(27)
lista.insere_inicio(30)
lista.insere_inicio(15)
lista.insere_fim(5)

print(lista.exibir())
# lista.remove_inicio()
lista.remove_fim()
print(lista.exibir())
print(lista.pesquisa(30))

lista.remove(27)
print(lista.exibir())
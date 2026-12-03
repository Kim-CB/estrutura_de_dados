from exerc_2 import ListaSequencial

l = ListaSequencial(5)

l.insere_inicio(40)
l.insere_inicio(10)
l.insere_inicio(10)
l.insere_inicio(40)
print(l.v)

l.remove_fim()
print(l.v)

l.resize()
print(l.v)
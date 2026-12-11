from lista_ordenada import ListaOrdenada
import timeit

# Teste

lista = ListaOrdenada()
print(lista.v)

lista.inserir(46)
lista.inserir(98)
lista.inserir(12)
lista.inserir(80)
lista.inserir(62)

print(lista.v)

lista.remover(3)
print(lista.v)


print("pesquisa base", lista.pesquisa(62))
print("pesquisa ordenada", lista.pesquisa_ordenada(62))
print("pesquisa binaria", lista.pesquisa_binaria(62))
print("pesquisa binaria", lista.pesquisa_binaria(46))

repeticoes = 1_000_000

tempo_base = timeit.timeit(lambda:lista.pesquisa(62), number=repeticoes)
tempo_ordenada = timeit.timeit(lambda:lista.pesquisa_ordenada(62), number=repeticoes)
tempo_binaria = timeit.timeit(lambda: lista.pesquisa_binaria(62), number=repeticoes)


print("Tempo de pesquisa base: ", tempo_base)
print("Tempo de pesquisa ordenada: ", tempo_ordenada)
print("Tempo de pesquisa binaria: ", tempo_binaria)
from time import sleep
import random

from exerc_2 import ListaSequencial


def random_list():
    n = random.randint(5,10)
    lista = ListaSequencial(n)

    while not lista.cheia():
        i = random.randrange(0,100)
        lista.insere_inicio(i)
        print(lista.v)
        sleep(1)


random_list()

# l = ListaSequencial(5)

# l.insere_inicio(40)
# print(l.v)
# time.sleep(1)
# l.insere_inicio(10)
# print(l.v)
# time.sleep(1)
# l.insere_inicio(10)
# print(l.v)
# time.sleep(1)
# l.insere_inicio(40)
# print(l.v)

# time.sleep(1)
# l.remove_fim()
# print(l.v)

# time.sleep(1)
# l.resize()
# print(l.v)
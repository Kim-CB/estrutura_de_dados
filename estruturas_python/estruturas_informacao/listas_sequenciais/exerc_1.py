import msvcrt

from lista_sequencial import ListaSequencial


def menu_opcoes():
    l = ListaSequencial(5)
    print("""               EDITOR DE LISTAS
            1 - EXIBIR LISTA
            2 - INSERIR
            3 - REMOVER
            4 - EXIBIR ELEMENTO
            5 - EXIBIR POSIÇÃO
            6 - ESVAZIAR

            ESC - SAIR
            DIGITE SUA OPÇÃO
                """)
    while True:
        print("Opção: ", end="", flush=True)
        tecla = msvcrt.getch()
        if tecla == b"\x1b":
            break
        print(tecla.decode(errors="replace"))
        try:
            opcao = int(tecla)
        except ValueError:
            print("Opção inválida.")
            continue

        if opcao == 1:
            print("Lista:", l.v)
        elif opcao == 2:
            numero = int(input("Digite o numero: "))
            posicao = int(input("Digite a posição: "))
            l.insere(posicao, numero)
            print(l.v)
        elif opcao == 3:
            print(l.v)
            remocao = int(input("Escolha a posição a ser removida: "))
            l.remove(remocao)
            print(l.v)
        elif opcao == 4:
            elemento = int(input("Qual elemento quer pesquisar? "))
            print("Posição: ",l.pesquisa(elemento))
        elif opcao == 5:
            exibir = int(input("Qual posição quer ver? "))
            print("O número ",l.get(exibir)," está na posição ",exibir)
        elif opcao == 6:
            print("Lista antes de esvaziar: ",l.v)
            for i in range(l.n):
                i = 0
                l.remove(i)
                print("Lista esvaziada: ",l.v)
        else:
            print("Opção não existente.")


menu_opcoes()
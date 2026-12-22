from pilha_sequencial import Pilha

def menu():
    p = Pilha()
    print("""           EDITOR DE PILHA
            1 - EMPILHAR
            2 - DESEMPILHAR
            3 - EXIBIR ELEMENTO DO TOPO
            4 - EXIBIR A LISTA
            5 - ESVAZIAR A LISTA
            """)

    while True:

        opcao = int(input("DIGITE SUA OPCAO:"))

        if opcao == 1:
            n = int(input("Digite o numero:"))
            p.push(n)
        elif opcao == 2:
            p.pop()
        elif opcao == 3:
            print(p.peek())
        elif opcao == 4:
            print(p.v)
            print(len(p.v))
        elif opcao == 5:
            while not p.vazia():
                p.pop()
        elif opcao == 6:
            return

menu()
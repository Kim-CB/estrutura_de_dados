from fila_sequencial import Fila as fila_sequencial
from fila_encadeada import Fila as fila_encadeada


def main():

    while True:
        print("""ESCOLHA UM TIPO DE FILA, 
                (1) - FILA SEQUENCIAL
                (2) - FILA ENCADEADA
                (3) - SAIR
            """)
        escolha = int(input("QUAL FILA? "))
        
        if escolha == 1:
            f = fila_sequencial()
            while True:
                print("""       EDITOR DE FILA
                        1 - INSERIR
                        2 - REMOVER
                        3 - EXIBIR PRIMEIRO ELEMENTO
                        4 - EXIBIR A FILA
                        5 - ESVAZIAR A FILA
                        6 - SAIR
                    """)
                opcao = int(input("DIGITE SUA OPÇÃO: "))
                if opcao == 1:
                    insercao = input("VALOR A SER INSERIDO: ")
                    f.enqueue(insercao)
                elif opcao == 2:
                    print(f"Valor removido: {f.dequeue_v2()}")
                elif opcao == 3:
                    print(f"Primeito elemento: {f.peek()}")
                elif opcao == 4:
                    print(f.exibir())
                elif opcao == 5:
                    while not f.vazia():
                        f.dequeue_v2()
                elif opcao == 6:
                    return False
                else:
                    print("Escolha uma opção de números do menu.")
        elif escolha == 2:
            f = fila_encadeada()
            while True:
                print("""       EDITOR DE FILA
                        1 - INSERIR
                        2 - REMOVER
                        3 - EXIBIR PRIMEIRO ELEMENTO
                        4 - EXIBIR A FILA
                        5 - ESVAZIAR A FILA
                        6 - SAIR
                    """)

                opcao = int(input("DIGITE SUA OPÇÃO: "))
                if opcao == 1:
                    insercao = input("VALOR A SER INSERIDO: ")
                    f.enqueue(insercao)
                elif opcao == 2:
                    print(f"Valor removido: {f.dequeue()}")
                elif opcao == 3:
                    print(f"Primeito elemento: {f.peek()}")
                elif opcao == 4:
                    print(f.exibir())
                elif opcao == 5:
                    while not f.vazia():
                        f.dequeue()
                elif opcao == 6:
                    return False
                else:
                    print("Escolha uma opção de números do menu.")
        elif escolha == 3:
            return False

main()
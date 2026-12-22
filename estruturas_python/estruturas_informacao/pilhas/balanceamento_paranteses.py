""" Uma aplicacao interessante que utiliza uma estrutura de dados do tipo Pilha e a verificacao do balanceamento dos parentesis de uma expressao matematica.
Uma expressao matematica e bem formada se o numero de parentesis e par, sendo que para cada(deve existir um).
A ideia consiste em utilizar um pilha para empilhar cada abre parentesis que aparece na expressao e ao encontrar um fecha parenteses, devemos desempilhar o seu par da pilha.
    -> Se ao final do processo a pilha estiver vazia, ou seja, para cada (existe um respectivo), entao a formula e considerada valida.
"""

from pilha_implementacao_dinamica import Pilha

def verifica_expressao_simples(expressao):
    """Apenas parentesis sao permitidos na expressao: (, )"""
    s = Pilha()
    balanceado = True
    indice = 0 # primeira posicao na expressao
    n = len(expressao) # qtde de caracteres 
    # Enquanto nao chegar no final e estiver balanceado
    while indice < n and balanceado:
        # Obtem o simbolo atual
        simbolo = expressao[indice]
        # Se for abre parentesis, empilha
        if simbolo == "(":
            s.push(simbolo)
        # Se for fecha parentesis, o abre tem que estar na pilha
        # Se nao estiver na pilha, nao esta balanceado
        elif simbolo == ")":
            if s.vazia():
                balanceado = False 
            else: # Se abre parentesis esta na pilha, desempilha
                s.pop()
        # Passa para o proximo caracter da expressao
        indice += 1
    # Se ao final estiver balanceado e nao sobrou nada na pilha, OK
    if balanceado and s.vazia():
        return True
    else:
        return False

"""
• Modifique a função anterior de modo a permitir expressões matemáticas
compostas com parênteses, colchetes e chaves, como em:
{ [ (1 + 2) + (3 + 4) ] * 2 }
• No caso de expressões compostas, em que existem vários tipos de símbolos,
como {, [ e (, ao desempilhar o fechamento, devemos nos atentar se o par é bem
formado, ou seja, se temos ( ), [ ] ou { }.
"""

def verifica_expressao_exercicio(expressao):
    """Apenas parentesis sao permitidos na expressao: (, )"""
    s = Pilha()
    balanceado = True
    indice = 0 # primeira posicao na expressao
    n = len(expressao) # qtde de caracteres 
    # Enquanto nao chegar no final e estiver balanceado
    while indice < n and balanceado:
        # Obtem o simbolo atual
        simbolo = expressao[indice]
        # Se for abre parentesis, empilha
        if simbolo == "("|"["|"{":
            s.push(simbolo)
        # Se for fecha parentesis, o abre tem que estar na pilha
        # Se nao estiver na pilha, nao esta balanceado
        elif simbolo == ")"|"]"|"}":
            if s.vazia():
                balanceado = False 
            else: # Se abre parentesis esta na pilha, desempilha
                s.pop()
        # Passa para o proximo caracter da expressao
        indice += 1
    # Se ao final estiver balanceado e nao sobrou nada na pilha, OK
    if balanceado and s.vazia():
        return True
    else:
        return False

if __name__ == '__main__':
    print('Expressoes simples')
    print(verifica_expressao_simples('((1 + 2) * (3 + 4)) - (5 + 6)'))
    print(verifica_expressao_simples('((1 + 2) * (3 + 4))))'))

 
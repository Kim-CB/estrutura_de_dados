"""Exercício 1.2 - Livro: Estrutura de Dados com Python - Pat Morin
Uma palavra Dyck é uma sequência de +1s e -1s com propriedade de que soma de qualquer prefixo da sequência nunca é negativa.
Por exemplo, +1, -1, +1, -1 é uma palavra Dyck, mas +1, -1, -1, +1 não é uma palavra Dyck pois o prefixo +1-1-1 < 0. 
Descreva qualquer relação entre palavras Dyck e as operações da interface Stack, push(x) e pop()."""

# Linguagem Dyck é uma sequência balanciada de parentêses
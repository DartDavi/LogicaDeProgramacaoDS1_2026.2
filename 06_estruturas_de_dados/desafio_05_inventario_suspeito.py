"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:
itens = ["computador", "mouse", "teclado", "mouse", "computador"]

estoque = {
    "computador": 5,
    "mouse": 10,
    "teclado": 3
}

itens_unicos = set(itens)

print("Itens únicos:")
print(itens_unicos)

for item in itens_unicos:
    quantidade = estoque.get(item, 0)
    print(f"{item}: {quantidade}")
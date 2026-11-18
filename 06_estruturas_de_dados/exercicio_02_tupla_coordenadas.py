"""
EXERCÍCIO 02: Tupla de Coordenadas e Imutabilidade
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma tupla com as cidades ("Tianguá", "São Benedito").
Tente alterar a posição 1 e use try-except para capturar o TypeError,
exibindo uma mensagem explicativa sobre imutabilidade.
"""

# TODO: Desenvolva o algoritmo abaixo:

cidades = ("Tianguá", "São Benedito")

print("Cidades cadastradas:")
print(cidades)

try:
    cidades[1] = "Ubajara"

except TypeError:
    print("\nNão foi possível alterar a cidade!")
    print("As tuplas são imutáveis e não permitem alterações.")

print("\nTupla final:")
print(cidades)

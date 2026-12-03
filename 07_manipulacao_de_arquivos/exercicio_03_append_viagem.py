"""
EXERCÍCIO 03: Adição ao Final de Arquivo (Append)
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Abra o arquivo `despesas_viagem.txt` no modo 'a' e anexe uma nova linha
de despesa sem apagar o histórico anterior.
"""

despesa = input("Digite o nome da despesa: ")
valor = input("Digite o valor da despesa: ")

with open("despesas_viagem.txt", "a") as arquivo:
    arquivo.write(f"{despesa} - R$ {valor}\n")

print("Despesa adicionada com sucesso!")
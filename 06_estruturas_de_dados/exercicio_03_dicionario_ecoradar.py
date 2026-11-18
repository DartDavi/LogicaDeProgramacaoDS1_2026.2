"""
EXERCÍCIO 03: Dicionário da Equipe EcoRadar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Estruture um dicionário com 3 membros (matrícula -> cargo).
Leia uma matrícula via terminal e exiba a função correspondente cadastrada.
"""

# TODO: Desenvolva o algoritmo abaixo:
equipe = {
    "001": "Pesquisador",
    "002": "Analista",
    "003": "Coordenador"
}

matricula = input("Digite sua matrícula: ")

cargo = equipe.get(matricula, "Matrícula não encontrada")

print(" EcoRadar ")
print("Matrícula:", matricula)
print("Cargo:", cargo)
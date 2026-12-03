"""
EXERCÍCIO 01: Gerenciador de Contexto e Log de Rede
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Use `with open("acessos_laboratorio.txt", "w")` para criar e salvar
os horários de entrada e saída de 3 turmas no laboratório.
"""

# TODO: Desenvolva o algoritmo abaixo:
with open("acessos_laboratorio.txt", "w") as arquivo:
    arquivo.write("Turma 1 - Entrada: 07:30 | Saída: 08:20\n")
    arquivo.write("Turma 2 - Entrada: 08:20 | Saída: 09:30\n")
    arquivo.write("Turma 3 - Entrada: 09:30 | Saída: 10:20\n")

print("Horários salvos com sucesso!")
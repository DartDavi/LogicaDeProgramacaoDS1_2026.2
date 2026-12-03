"""
EXERCÍCIO 04: Contagem de Falhas em Logs
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia um arquivo de texto e conte a frequência de palavras-chave de erro
exibindo o relatório consolidado.
"""

# TODO: Desenvolva o algoritmo abaixo:
nome_arquivo = input("Digite o nome do arquivo de log: ")

erros = 0
falhas = 0

try:
    with open(nome_arquivo, "r") as arquivo:
        for linha in arquivo:
            if "ERROR" in linha:
                erros += 1

            if "FAIL" in linha:
                falhas += 1

    print("\nRELATÓRIO DE LOGS")
    print("Quantidade de ERROR:", erros)
    print("Quantidade de FAIL:", falhas)
    print("Total de ocorrências:", erros + falhas)

except FileNotFoundError:
    print("Arquivo não encontrado! Verifique o nome e tente novamente.")
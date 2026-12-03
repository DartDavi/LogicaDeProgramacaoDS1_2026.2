"""
DESAFIO 06: AUDITORIA E ANÁLISE DE LOGS SUSPEITOS
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Abra um arquivo de log, percorra suas linhas e contabilize quantas vezes
as palavras "ERROR" ou "FAIL" aparecem.
"""

# TODO: Desenvolva o script de auditoria abaixo:
arquivo = open("LogicaDeProgramacaoDS1_2026.2/07_manipulacao_de_arquivos/log.txt", "r")

erros = 0
falhas = 0

for linha in arquivo:
    if "ERROR" in linha:
        erros += 1

    if "FAIL" in linha:
        falhas += 1

arquivo.close()

print("Quantidade de ERROR:", erros)
print("Quantidade de FAIL:", falhas)
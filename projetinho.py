import csv

# abre o arquivo csv
with open('dados.csv', newline='') as arquivo:
    leitor = csv.reader(arquivo)

    # pula o cabeçalho
    next(leitor)

    notas = []
    for linha in leitor:
        nota = float(linha[1])  # pega a segunda coluna
        notas.append(nota)

# calcula a média
media = sum(notas) / len(notas)

print("Notas:", notas)
print("Média das notas:", media)


lista = ["Ana", "João", "Maria", "Ana", "Jorge", "Maria", "Henrique", "Marcos", "João"]
Sduplicatas = []

for nome in lista:
    if nome not in Sduplicatas:
        Sduplicatas.append(nome)

print(Sduplicatas)
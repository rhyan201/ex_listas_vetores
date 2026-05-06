lista = [19,100,230,323,12,32,1,-12,10]

maior = lista[0]
menor = lista[0]

for num in lista:
    if num > maior:
        maior = num
    elif num < menor:
        menor = num

print(maior)
print(menor)
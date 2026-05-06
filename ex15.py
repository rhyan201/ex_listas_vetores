lista = [1,2,3,4,5]
print(lista)

casas = int(input("Quantas casas andar a lista? "))

casas = casas%len(lista)
lista = lista[-casas:] + lista[:-casas]

print(lista)
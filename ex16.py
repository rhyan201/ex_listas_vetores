lista1 = [1,2,3,4,5,6,7,8,9]
lista2 = [1,3,5,7,9,123,3123,452]
intersecao = []

for n in lista1:
    if n in lista2:
        intersecao.append(n)
print(intersecao)
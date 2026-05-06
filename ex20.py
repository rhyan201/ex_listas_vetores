lista = []

qtd = int(input("Quantos elementos vao ser adicionados a lista? "))
for i in range(qtd):
    numeros = int(input(f"Digite o {i + 1}° número: "))
    lista.append(numeros)

def permutacoes(lista1):
    if len(lista1) <= 1:
        return [lista1]

    resultado = []

    for i in range(len(lista1)):
        elemento = lista1[i]

        resto = lista1[:i] + lista1[i+1:]

        for p in permutacoes(resto):
            resultado.append([elemento] + p)

    return resultado


print(permutacoes(lista))
lista_a = [1 , 3 , 5 ,7 , 9, 11]
lista_b = [2, 4, 6, 8, 10]

def intercalar_lista(a, b):
    nova_lista = []
    menor = min(len(a), len(b))
    for i in range(menor):
        nova_lista.append(a[i])
        nova_lista.append(b[i])

    nova_lista += a[menor:] + b[menor:]

    return nova_lista

resultado = intercalar_lista(lista_a, lista_b)
print(resultado)
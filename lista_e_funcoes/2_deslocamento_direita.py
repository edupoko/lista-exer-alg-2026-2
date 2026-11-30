lista = [1, 2, 3, 4]

def deslocar_direita(lista, n):
    nova_lista = lista[-n:] + lista[:-n]
    return nova_lista

deslocado = deslocar_direita(lista, 2)
print(deslocado)
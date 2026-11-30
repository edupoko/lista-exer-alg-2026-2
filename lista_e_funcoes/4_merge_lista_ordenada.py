lista_a = [1, 6, 10 , 4 , 14, 6, 7, 8, 23, 22]
lista_b = [33, 4, 13, 8, 10, 12, 17, 16, 18, 22, 27, 24, 26 ,28]
lista_a.sort()
lista_b.sort()

def merge_lista():
    i = 0
    j = 0
    nova_lista = []

    while i < len(lista_a) and j < len(lista_b):
        
        if lista_a[i] < lista_b[j]:
            nova_lista.append(lista_a[i])
            i += 1
        elif lista_a[j] < lista_b[i]:
            nova_lista.append(lista_b[j])
            j += 1
        else:
            i += 1
            j += 1

    nova_lista += lista_a[i:] + lista_b[j:]

    print(nova_lista)

merge_lista()
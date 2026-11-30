lista = [1, 2, 3, 4, 5, 6, 7, 8]
k = 5

def media_movel(lista, k):
    janelas = []
    if k > len(lista):
        print("Valor da janela maior que a lista")
    else:
        for i in range(len(lista) - k + 1):
            print(lista[i:i + k])

media_movel(lista, k)
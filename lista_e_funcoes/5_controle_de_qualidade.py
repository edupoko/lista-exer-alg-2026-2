pesos = (165, 135, 150, 130, 140, 170, 100, 90, 85, 200)

def classifar(pesos, min, max):
    aprovados = []
    descartados = []

    for peso in pesos:
        if peso < min or peso > max:
            descartados.append(peso)
        else:
            aprovados.append(peso)

    perda = (len(descartados) / len(pesos)) * 100

    return aprovados, descartados, perda

a, b, p = classifar(pesos, 135, 170)
print(f"Aprovados: {a} | Descartados: {b} | Perda: {p}%")
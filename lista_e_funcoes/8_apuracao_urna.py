votos = [13, 22, 13, 0, 13, 22, 22, 0, 13, 22, 0, 13, 22, 22, 13, 0, 22]

def apurar_urnas(votos):
    resumo = []
    total_lula = 0
    total_flavio = 0
    brancos = 0

    for v in votos:
        if v == 13:
            total_lula += 1
        elif v == 22:
            total_flavio += 1
        else:
            brancos += 1

    resumo.append([13, total_lula])
    resumo.append([22, total_flavio])

    ganhador = None
    maior = 0

    for id, total in resumo:
        if id != 0 and total > maior:
            maior = total
            ganhador = id

    return ganhador, maior, (brancos / len(votos)) * 100

ganhador, maior, brancos = apurar_urnas(votos)
print(f"Ganhador {ganhador} | Total de votos {maior} | Total brancos {brancos:.2f}%")


    

    
trajetos = (255500, 225000, 27500, 265000, 235000, 270000, 30000)

def alertar_frota(trajetos, limite):
    total = 0
    dia = None
    revisao = False

    for trajeto in trajetos:
        total += trajeto
        if total > limite:
            dia = trajetos.index(trajeto)
            revisao = True

    return total, dia, revisao

total, dia, revisao = alertar_frota(trajetos, 1000000)
print(f"Total de KM: {total} | Dia em que ultrapassou: {dia} | Precisa de manutenção {revisao}")
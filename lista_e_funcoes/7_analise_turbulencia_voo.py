altitudes = [10000, 10200, 10650, 9500, 9450, 9600, 9580, 9000, 9400, 9390]

def analise_turbulencia(altitudes):
    maior_queda = 0
    severa = False

    for i in range(1, len(altitudes)):
        if (altitudes[i - 1]) - altitudes[i] > 500:
            severa = True
            
        if maior_queda < (altitudes[i - 1]) - altitudes[i]:
            maior_queda = (altitudes[i - 1]) - altitudes[i]

    return severa, maior_queda

severa, queda = analise_turbulencia(altitudes)
print(f"Foi severo: {severa} | Maior queda registrada: {queda}")



                   

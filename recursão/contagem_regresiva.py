def contagem_regressiva(n):
    if n < 1:
        return 0
    print(n)
    return contagem_regressiva(n - 1)

print(contagem_regressiva(10))
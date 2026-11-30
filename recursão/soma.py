array = [1, 2, 3, 4, 5]

def recursao_soma(array):
    if len(array) == 0:
        return 0
    elif len(array) == 1:
        return array[0]
    
    return array[0] + recursao_soma(array[1:])

print(recursao_soma(array))
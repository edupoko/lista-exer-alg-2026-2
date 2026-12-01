def mdc(a, b):
    if b == 0:
        return a
    print(a, b)
    return mdc(b, a % b)

print(mdc(48, 18))

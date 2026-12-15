s = c = 0
while True:
    n = int(input('Digite um numero (999 para parar): '))
    if n == 999:
        break
    c = c + 1
    s = s + n
print(f'A soma dos {c} valores foi {s}')
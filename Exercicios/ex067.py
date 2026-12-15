while True:
    print('-' * 34)
    n = int(input('Quer ver a tabuada de qual valor? '))
    print('-' * 34)
    if n < 0:
        break
    c = 0
    while c < 10:
        c = c + 1
        r = n * c
        print(f'{n} x {c} = {r}')
print('Programa tabuada encerrado. Volte sempre!')

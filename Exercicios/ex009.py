n = int(input('Digite um numero para ver sua tabuada: '))
print('-' * 25)
for i in range(1, 11):
    res = n * i
    print('A tabuada de {} x {:2} = {} '.format(n, i, res))
print('-' * 25)




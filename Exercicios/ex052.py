tot = 0
n = int(input('Digite um numero: '))
for i in range(1, n + 1):
    if n % i == 0:
        print('\033[33m', end='')
        tot = tot + 1
    else:
        print('\033[31m', end='')
    print('{} '.format(i), end='')
print('\n\033[mO numero {} foi divisivel {} vezes'.format(n, tot))
if tot == 2:
    print('E por isso ele é primo!')
else:
     print('E por isso ele não é primo!'.format(n))
print('Fim!')

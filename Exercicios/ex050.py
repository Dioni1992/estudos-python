result = 0
c = 0
for count in range(1, 7):
    n = int(input('Digite o {} valor: '.format(count)))
    if n % 2 == 0:
       result = result + n
       c = c + 1
print('Você informou {} numeros pares e a soma foi {} '.format(c, result))
print('Fim! ')
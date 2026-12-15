c = 0
n = int(input('Digite o numero 999 para parar! '))
soma = 0
while n != 999:
    c = c + 1
    soma = soma + n
    n = int(input('Digite o numero 999 para parar! '))
print('Foram digitados {} numeros e a soma deles é {} '.format(c, soma))
soma = 0
count = 0
for impar in range(1, 501, 2):
    if impar % 3 == 0:
        count = count + 1
        soma = soma + impar
print('A soma de todos os {} valores solicitados é {} '.format(count, soma))


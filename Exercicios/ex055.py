for i in range(1, 6):
    peso = float(input('Peso da {}° pessoa: '.format(i)))
    if i == 1:
        maior = peso
        menor = peso
    if peso > maior:
       maior = peso
    if peso < menor:
        menor = peso
print('Maior peso KG {} '.format(maior))
print('Menor peso KG {} '.format(menor))
n = ' '
soma = qt = media = menor = maior = 0
while n != 'N':
    nu = int(input('Digite um numero: '))
    qt = qt + 1
    soma = soma + nu
    if qt == 1:
        maior = menor = nu
    else:
        if nu > maior:
            maior = nu
        if nu < menor:
            menor = nu
    n = str(input('Deseja continuar? [S/N] : ')).upper().strip()[0]
media = soma / qt
print('Você digitou {} numeros\nO maior numero é {}\nO menor numero é {}\nA mèdia é {} '.format(qt,maior, menor, media))
from datetime import date
atual = date.today().year
maior = 0
menor = 0
for i in range(1, 8):
    ano = int(input('Em que ano a {}° pessoa nasceu? '.format(i)))
    idade = atual - ano
    if  idade >= 21:
        maior = maior + 1
    else:
        menor = menor + 1
print('{} pessoas são maiores de idade! '.format(maior))
print('{} pessoas são menores de idade! '.format(menor))
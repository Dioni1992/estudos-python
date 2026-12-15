from datetime import date
atual = date.today().year
ano = int(input('Informe a data de nascimento do atleta! '))
idade = atual - ano
if idade <= 9:
    print('O atleta tem {} anos e sua categoria é Mirim '.format(idade))
elif idade <= 14:
    print('O atleta tem {} anos e sua categoria é infantil '.format(idade))
elif idade <= 19:
    print('O atleta tem {} anos e sua categoria é junior '.format(idade))
elif idade <= 25:
    print('O atleta tem{} anos e sua categoria é Sênior '.format(idade))
else:
    print('O atleta tem {} anos e sua categoria é master '.format(idade))
from datetime import date
atual = date.today().year
anoNascimento = int(input('Qual é o seu ano de nascimento? '))
idade = atual - anoNascimento
if idade == 18:
    print('Você tem {} anos, você ja pode se alistar '.format(idade))
elif idade < 18:
    print('Você tem {} anos, falta {} anos para se alistar'.format(idade, (18 - idade)))
else:
    print('Você tem {} anos e nao pode se alistar, você passou {} anos da idade permitida '.format(idade, (idade - 18)))
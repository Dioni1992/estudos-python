nota1 = float(input('Informe a nota do aluno: '))
nota2 = float(input('Informe a segunda nota: '))
media = (nota1 + nota2) / 2
if media < 5:
    print('Você esta reprovado, sua média foi {} pontos '.format(media))
elif media <= 6.9:
    print('Você esta em recuperação, sua média foi {} pontoa '.format(media))
else:
    print('Você esta aprovado, sua média foi {} pontos '.format(media))
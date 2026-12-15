peso = float(input('Informe o peso! '))
altura = float(input('Informe a altura! '))
imc = peso / (altura ** 2)
if imc < 18.5:
    print('Seu IMC é {:.2f} e você esta abaixo do peso! '.format(imc))
elif 18.5 <= imc < 25:
    print('Seu IMC é {:.2f} e você esta com o peso ideal! '.format(imc))
elif 25 <= imc < 30:
    print('Seu IMC é {:.2f} e você esta com sobrepeso! '.format(imc))
elif 30 <= imc < 40:
    print('Seu IMC é {:.2f} e você esta com obesidade! '.format(imc))
else:
    print('Seu IMC é {:.2f} e você esta com obesidade morbida! '.format(imc))
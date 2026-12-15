velocidade = int(input('Digite a velocidade do carro: '))
if velocidade > 80:
    print('Sua velocidade esta acima de {}km/h e'
          ' o valor da multa vai ser de R${} reais pelo'
          ' acrescimo de 7 reais por km'.format(velocidade, (velocidade - 80) * 7))
else:
    print('Velocidade normal, tenha um bom dia:')
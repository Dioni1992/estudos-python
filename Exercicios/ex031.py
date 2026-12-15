dist = float(input('Qual a distancia da sua viagem? '))
if dist <= 200:
    print('A quilometragem é {} Km e o valor da passagem é R${} reais'.format(dist, dist * 0.50))
else:
    print('A quilometragem rodada é {}Km e o valor da passagem é R${} reais'.format(dist, dist * 0.45))
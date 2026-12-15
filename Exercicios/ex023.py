numero = input('Digite um numero: ')
numero = numero.zfill(4)
unidade = numero[3]
dezena = numero[2]
centena = numero[1]
milhar = numero[0]
#  u = num // 1 % 10
#  d = num // 10 % 10
#  c = num // 100 % 10
#  m = num // 1000 % 10
print('Unidade: {}\nDezena: {}\nCentena: {}\nMilhar: {} '.format(unidade, dezena, centena, milhar))
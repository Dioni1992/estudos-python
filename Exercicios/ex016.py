from math import trunc, floor
numero = float(input('Digite um numero real: '))
print('O numero {} tem a parte inteira {}'.format(numero, int(numero)))
print('O numero {} tem a parte inteira {}'.format(numero, trunc(numero)))
print('O numero {} tem a parte inteira {}'.format(numero, floor(numero)))
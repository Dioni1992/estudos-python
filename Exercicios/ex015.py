dias = int(input('Por quantos dias ele foi alugado? '))
km = float(input('Quantos quilometros o carro percorreu? '))
pago = (dias * 60) + (km * 0.15)
print('O total a pagar é de R${:.2f}'.format(pago))
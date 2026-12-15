numeros = list()
listarPar = list()
listaImpar = list()
while True:
    n  = int(input('Digite um numero: '))
    numeros.append(n)
    if n % 2 == 0:
        listarPar.append(n)
    else:
        listaImpar.append(n)
    s = input('Quer continuar? [S/N]: ').upper()
    if s == 'N':
        break
print(f'A lista completa é {numeros} ')
print(f'A lista de pares é {listarPar} ')
print(f'A lista de impares é {listaImpar} ')
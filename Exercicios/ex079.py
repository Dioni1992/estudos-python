numero = list()
while True:
    n = int(input('Digite um valor: '))
    if n in numero:
       print('Valor duplicado! Não vou adicionar...')
    else:
       numero.append(n)
       print('Valor adicionado com sucesso...')
    c = input('Deseja continuar? [S/N] ').upper()
    if c == 'N':
         break
numero.sort()
print(f'Você digitou os valores {numero}' )
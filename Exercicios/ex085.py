lista = []
for c in range(1, 8):
    lista.append(int(input(f'Digite o {c}° valor: ')))
    lista.sort()
print('Os valores pares digitados foram: ', end='')
for p in lista:
    if p % 2 == 0:
        print(f'{p}', end=' ')
print()
print(f'Os valores impares digitados foram: ', end='')
for i in lista:
    if i % 2 == 1:
       print(f'{i}' , end=' ')
print()
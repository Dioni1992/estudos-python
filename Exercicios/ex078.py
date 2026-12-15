valores = []

for cont in range(0, 5):
    valores.append(int(input(f'Digite um valor {cont}:')))

print(f'Os valores digitados foram {valores}')

maior = max(valores)
menor = min(valores)

print(f'O maior valor digitado foi {maior} nas posições ', end='')

for c, v in enumerate(valores):
    if v == maior:
        print(c, end='... ')

print(f'\nO menor valor digitado foi {menor} nas posições ', end='')

for c, v in enumerate(valores):
    if v == menor:
        print(c, end='... ')

print()
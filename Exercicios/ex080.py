numero = []
for cont in range(0, 5):
    n = int(input('Digite um valor: '))
    for c, v in enumerate(numero):
      if n < v:
         numero.insert(c, n)
         print(f'Adicionado a posição {c} da lista...')
         break
    else:
      numero.append(n)
      print('Adicionado ao final da lista...')
print(f'Os valores digitados em ordem foram {numero} ')
print('-' * 30)
print('LOJA SUPER BARATÃO')
print('-' * 30)
total = cont = 0
menorPreco = float('inf')
nomeMenor = ' '
while True:
   nomeProduto = str(input('Nome do produto: ')).strip()
   precoProduto = float(input('Preço: R$'))
   c = str(input('Quer continuar? [S/N] ')).strip().upper()
   total = total + precoProduto
   if precoProduto > 1000:
       cont += 1
   if precoProduto < menorPreco:
       menorPreco = precoProduto
       nomeMenor = nomeProduto
   if c == 'N':
       break
print(f'O total das compras foi R${total} reais ')
print(f'Temos {cont} produtos custando mais de R$1000 reais ')
print(f'O produto mais barato foi {nomeMenor} que custa R${menorPreco} reais ')

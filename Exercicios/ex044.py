preco = float(input('Informe o valor do produto! '))
pagamento = int(input('Qual a forma de pgamento? \n'
'1 = A vista dinheiro ou cheque\n'
'2 = A vista no cartão\n'
'3 = 2x no cartão\n'
'4 = 3x ou mais no cartão \nOpção: '))
if pagamento == 1:
    print('O pagamento foi a vista e o produto teve 10% de desconto {} '.format( preco - (preco * 10) / 100))
elif pagamento == 2:
    print('O pagamento foi a vista no cartão e o produto teve 5% de desconto {} '.format( preco - (preco * 5) / 100))
elif pagamento == 3:
    print('O pagamento foi feito parcelado em 2 vezes no cartão, preço normal {} '.format(preco ))
elif pagamento == 4:
    print('O produto foi parcelado em 3 parcelas ou mais por isso'
          ' teve acrescimo de 20% de juros {} '.format(preco + (preco * 20) / 100))
else:
    print('Forma de pagamento não valido, digite outra forma de pagamento.......Obrigado!')
p = float(input('Digite o preço do produto R$'))
desconto = p * 0.05
novop = p - desconto
print('O preço do produto sem desconto é R${} com o desconto de 5% é R${:.2f}, '
      'preço final com desconto R${:.2f}'.format(p,desconto, novop))
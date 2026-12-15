valorCasa = float(input('Valor da casa: R$'))
salario = float(input('Valor do salário: R$'))
anos = int(input('Quantos anos de financiamento? '))
prestacao = valorCasa / (anos * 12)
if prestacao > salario * 30 / 100:
    print('O seu empréstimo foi negado, o valor da parcela ficou R${:.2f} reais ele ultrapassou os 30% do seu salario '.format(prestacao))
else:
    print('Emprestimo aprovado! ')
    print('O valor da parcela sera R$ {:.2f} reais'.format(prestacao))
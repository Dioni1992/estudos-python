salario = float(input('Digite o salario atual R$'))
novo = salario + (salario * 15 / 100)
print('Salario atual R${:.2f}, com aumento de 15% o novo salario é R${:.2f}'.format(salario,novo))
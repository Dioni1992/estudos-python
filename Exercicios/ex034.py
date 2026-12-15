salario = float(input('Qual é o salario do funcionario? R$'))
if salario <= 1250:
    print('O salario atual do funcionario é R${:.2f} e com '
          'o aumento de 15% ele passara a ganhar R${:.2f} '.format(salario, salario + (salario * 15)/100))
else:
    print('O salario atual do funcionario é R${:.2f} e com '
          'o aumento de 10% ele passara a ganhar R${:.2f} '.format(salario, salario + (salario * 10)/100))
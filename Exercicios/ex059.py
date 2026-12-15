from time import  sleep
n1 = int(input('Informe o primeiro valor: '))
n2 = int(input('Informe o Segundo valor: '))
op = 0
resul = 0
while op != 5:
    op = int((input('''[1]Somar\n[2]Multimplicar\n[3]Maior\n[4]Novo\n[5]Sair\nQual é a sua opção: ''')))
    if op == 1:
         resul = n1 + n2
         print('A soma entre {} + {} = {} '.format(n1, n2, resul))
    elif op == 2:
         resul = n1 * n2
         print('A multiplicação entre {} * {} = {} '.format(n1, n2, resul))
    elif op == 3:
        if n1 > n2:
            resul = n1
            print('O maior numero entre {} e {} = {} '.format(n1, n2, resul))
        else:
            resul = n2
            print('O maior numero entre {} e {} = {} '.format(n1, n2, resul))
    elif op == 4:
         n1 = int(input('Informe o primeiro valor: '))
         n2 = int(input('Informe o Segundo valor: '))
    elif op > 5:
         print('Opção invalida!, digite outro valor ')
    sleep(2)
print('Fim do programa! ')

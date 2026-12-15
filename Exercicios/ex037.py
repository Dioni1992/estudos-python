numero = int(input('Digite um numero inteiro! '))
conversor = str(input('Digite:\n[ 1 ]Binário\n[ 2 ]Octal\n[ 3 ]Hexadecimal\nOpção: '))
if conversor == '1':
      print('Binário: ', bin(numero)[2:])
elif conversor == '2':
      print('Octal: ', oct(numero)[2:])
elif conversor == '3':
    print('Hexadecimal:', hex(numero)[2:])


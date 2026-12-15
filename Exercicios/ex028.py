from random import choice
import time
lista = [0,1,2,3,4,5]
sorteio = choice(lista)
n = int(input('Tente acertar o numero: '))
print('Penssandooo!!!')
time.sleep(3)
if n == sorteio:
    print('Você acertou, o numero digitado foi {} e o sorteado foi {}'.format(n, sorteio))
else:
    print('Voce errou, o numero digitado foi {} e o sorteado foi {}, tente novamente!'.format(n, sorteio))
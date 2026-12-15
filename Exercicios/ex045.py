from random import randint
import time
itens = ('pedra', 'papel', 'tesoura')
sorteio = randint(0, 2)
jogador = int(input('Escolha:\n[ 0 ] PEDRA!\n[ 1 ]PAPEL!\n[ 2 ] TESOURA! '))
print('Compudador jogando!!!')
time.sleep(3)
if sorteio == 0 and jogador == 2:
    print('O computador escolheu {} e você escolheu {}! ele venceu! '.format(itens[sorteio], itens[jogador]))
elif sorteio == 1 and jogador == 2:
    print('O computador escolheu {} e você escolheu {}! Você venceu!'.format(itens[sorteio], itens[jogador]))
elif sorteio == 2 and jogador == 0:
    print('O computador escolheu {} e você escolheu {}! Você venceu!'.format(itens[sorteio], itens[jogador]))
elif sorteio == 0 and jogador == 1:
    print('O computador escolheu {} e você escolheu {}! Você venceu!'.format(itens[sorteio], itens[jogador]))
elif sorteio == 2 and jogador == 1:
    print('O computador escolheu {} e você escolheu {}! ele venceu! '.format(itens[sorteio], itens[jogador]))
elif sorteio == 1 and jogador == 0:
    print('O computador escolheu {} e você escolheu {}! ele venceu! '.format(itens[sorteio], itens[jogador]))
elif sorteio == 2 and jogador == 2:
    print('O computador escolheu {} e você escolheu {}! Empate!'.format(itens[sorteio], itens[jogador]))
elif sorteio == 1 and jogador == 1:
    print('O computador escolheu {} e você escolheu {}! Empate! '.format(itens[sorteio], itens[jogador]))
elif sorteio == 0 and jogador == 0:
    print('O computador escolheu {} e você escolheu {}! Empate! '.format(itens[sorteio], itens[jogador]))
else:
    print('Esse nome não existe no jogo, tente novamente! ')
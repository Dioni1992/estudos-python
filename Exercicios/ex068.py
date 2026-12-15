from random import randint
count = 0
scolha = ' '
while True:
    computador = randint(0, 10)
    jogador = int(input('Diga um valor: '))
    scolha = str(input('Par ou impar? [P/I]: ')).strip().upper()
    soma = computador + jogador
    if scolha == 'P' and soma % 2 == 0:
       print('=-=' * 10)
       print(f'você jogou {jogador} e o computador {computador}. Total de {soma} Deu par')
       print('Você venceu!\nVamos Jogar novamente.....')
       print('=-=' * 10)
    elif scolha == 'I' and soma % 2 == 1:
       print('=-=' * 10)
       print(f'você jogou {jogador} e o computador {computador}. Total de {soma} Deu impar')
       print('Você venceu!\nVamos Jogar novamente.....')
       print('=-=' * 10)
    else:
       break
    count += 1
print('Você perdeu!')
print('=-=' * 10)
print(f'Game Over! Você venceu {count} vez.')

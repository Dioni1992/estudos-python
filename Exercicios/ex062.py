print('Gerador de PA')
print('-=' * 10)
t1 = int(input('Primeiro termo! '))
r = int(input('Razão! '))
termo = t1
count = 1
total = 0
mais = 10
while mais != 0:
    total = total + mais
    while count <= total:
        print('{} -> '.format(termo), end='')
        termo += r
        count += 1
    print('PAUSA')
    mais = int(input('Quantos termos você quer mostar a mais?'))
print('Progressão finalizada com {} termos mostrados. '.format(total))
print('Gerador de PA')
print('-=' * 10)
t1 = int(input('Primeiro termo! '))
r = int(input('Razão! '))
termo = t1
count = 1
while count <= 10:
    print('{} -> '.format(termo), end='')
    termo += r
    count += 1
print('Acabou')
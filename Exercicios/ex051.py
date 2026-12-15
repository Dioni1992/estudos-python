t1 = int(input('Primeiro termo! '))
r = int(input('Razão! '))
for c in range ( 1, 11):
    result = t1 + (c - 1) * r
    print(result, end = ' -> ')
print('Acabou')
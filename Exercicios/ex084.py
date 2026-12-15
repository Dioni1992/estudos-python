cadastro = list()
pes = list()
mai = men = 0
while True:
    cadastro.append(str(input('Nome: ')))
    cadastro.append(float(input('Peso: ')))
    if len(pes) == 0:
        mai = men = cadastro[1]
    else:
        if cadastro[1] > mai:
            mai = cadastro[1]
            if cadastro[1] < men:
                men = cadastro[1]
    pes.append(cadastro[:])
    cadastro.clear()
    c = str(input('Quer continuar? [S/N] ')).upper()
    if c == 'N':
        break
print(f'Ao todo, você cadastrou {len(pes)} pessoas. ')
print(f'O maior peso foi {mai}Kg. Peso de ', end='')
for p in pes:
    if p[1] == mai:
        print(f'[{p[0]}] ', end='')
print()
print(f'O menor peso foi {men}Kg. Peso de ', end='')
for p in pes:
    if p[1] == men:
        print(f'[{p[0]}] ', end='')
print()
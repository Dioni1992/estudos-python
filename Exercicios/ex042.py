r1 = float(input('Informe a primeira reta: '))
r2 = float(input('Informe a segunda reta: '))
r3 = float(input('Informe a terceira reta: '))
if r1 + r2 > r3 and r1 + r3 > r2 and r2 + r3 > r1:
    print('As três retas podem formar um triângulo: ')
    if r1 == r2 == r3:
        print('O triândulo é Equilatero! {}, {}, {}'.format(r1, r2, r3))
    elif r1 != r2 != r3 != r1:
        print('O triândulo é Escaleno! {}, {}, {}'.format(r1, r2, r3))
    else:
        print('O triândulo é Isósceles! {}, {}, {}'.format(r1, r2, r3))
else:
    print('As retas não formam um triângulo....informe outros valores: ')

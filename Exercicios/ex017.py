from math import hypot
oposto = float(input('Digite o cateto oposto: '))
adjacente = float(input('Digite o cateto adjacente: '))
hi = hypot(oposto, adjacente)
print('A soma do cateto oposto {} com o cateto adjacente {} é {:.2f}'.format(oposto, adjacente, hi))

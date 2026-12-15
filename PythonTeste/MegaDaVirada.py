import random

numeros = random.sample(range(1, 61), 6)
numeros.sort()

print('Mega da Virada:', *[f'{n:02}' for n in numeros])
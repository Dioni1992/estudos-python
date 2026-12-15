from random import choice
lista = []
for sorteado in range(1, 5):
     nome = input('Digite um nome: ')
     lista.append(nome)
sorteado = choice(lista)
print('O nome sorteado foi --> {}.'.format(sorteado))
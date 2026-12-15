from random import shuffle
lista = []
for lista_ordem in range(1, 5):
    nomes = input('Digite o nome: ')
    lista.append(nomes)
    shuffle(lista)
print('A ordem de apresentação será ')
print(lista)
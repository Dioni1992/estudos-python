frase = str(input('Digite uma frase: ')).lower().strip()
contador = frase.count('a')
posicao_inicial = frase.find('a') + 1
posicao_final = frase.rfind('a') + 1
print('A letra "A" aparece: {} vezes\n'
      'Posição inicial do A: {}\n'
      'E a posição final do A: {}'.format (contador, posicao_inicial, posicao_final))

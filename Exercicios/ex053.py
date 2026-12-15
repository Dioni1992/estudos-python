frase = str(input('Digite uma frase: ')).strip().upper()

# Remove os espaços e transforma tudo em maiúsculo
frase = frase.replace(' ', '')

# Inverte a frase
invertida = frase[::-1]
print('O inverso de {} é {}'.format(frase, invertida))
# Compara
if frase == invertida:
    print('A frase digitada é um palíndromo!')
else:
    print('A frase digitada não é um palíndromo!')

palavras = ('Aprender', 'Programar', 'Liguagem', 'Python', 'Curso', 'Gratis', 'Estudar',
            'Praticar', 'Trabalhar', 'Mercado', 'Programador', 'Futuro')
vogais = 'aeiouAEIOU'
for cont in range(len(palavras)):
    resul = ''
    for c in palavras[cont]:
        if c.lower() in vogais:
            resul += c
    print(f'Na palavra {palavras[cont].upper()} temos as vogais {resul}')
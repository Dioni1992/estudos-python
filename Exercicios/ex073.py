times = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Athletico-PR',
         'Bahia', 'Atlético-MG', 'Bragantino', 'Santos', 'São Paulo', 'Botafogo', 'Coritiba',
         'Vasco da Gama', 'Mirassol', 'Vitória', 'Internacional', 'Corinthians', 'Grêmio', 'Remo', 'Chapecoense')
print('-=' * 15)
print(f'Lista de times do Brasileirão: {times}')
print('-=' * 15)
print(f'Os 5 primeiros são {times[0: 5]}')
print('-=' * 15)
print(f'Os quatro ultimos são {times[-4:]}')
print('-=' * 15)
print(f'Times em ordem alfabética {sorted(times)}')
print('-=' * 15)
print(f'O time da Chapecoense esta ná {times.index("Chapecoense")+1}° posição')
print('-=' * 15)
nome = str(input('Digite o nome completo: ')).strip()
maiusc = nome.upper()
minusc = nome.lower()
total = len(nome.replace(' ', ''))
primeiro = nome.split()[0]
totalprimeiro = len(nome.split()[0])
print('O nome em maiusculo: {}\nEm minusculo: {}\nNome completo: {} letras'
      '\nSeu primeiro nome é {} e tem: {} letras'.format(maiusc,minusc, total,primeiro,totalprimeiro))

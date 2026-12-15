homens = 0
mulheresMenoresDe20 = 0
pessoaMaior = 0
while True:
    print('-' * 30)
    print('Cadastre uma pessoa')
    print('-' * 30)
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]:')).strip().upper()
    while sexo != 'F' and sexo != 'M':
        sexo = str(input('Sexo [M/F]:')).strip().upper()
    print('-' * 30)
    c = str(input('Quer continuar? [S/N]')).strip().upper()
    while c != 'S' and c != 'N':
        c = str(input('Quer continuar? [S/N]')).strip().upper()
    if idade > 18:
       pessoaMaior =  pessoaMaior + 1
    if sexo == 'M':
       homens = homens + 1
    if idade < 20 and sexo == 'F':
       mulheresMenoresDe20 = mulheresMenoresDe20 + 1
    if c == 'N':
           break
print(f'Total de pessoas com mais de 18 anos: {pessoaMaior} ')
print(f'Ao todo temos {homens} homens cadastrados')
print(f'E temos {mulheresMenoresDe20} mulheres com menos de 20 anos')
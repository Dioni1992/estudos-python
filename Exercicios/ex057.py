s = ''
s = str(input('Digite o sexo [M/F]: ')).upper().strip()[0]
while s not in 'M/F':
        s = str(input('Sexo invalido, digite novamente: ')).strip().upper()[0]
print('Sexo {}, sexo valido'.format(s))
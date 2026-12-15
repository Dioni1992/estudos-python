from math import sin, cos, tan, radians
angulo = int(input('Informe o angulo: '))
seno = sin(radians(angulo))
cosseno = cos(radians(angulo))
tangente = tan(radians(angulo))
print('O angulo informado é {}°\nSeno é {:.2f}\nCosseno é {:.2f}\nTangente é {:.2f}'.format(angulo,seno,cosseno,tangente))

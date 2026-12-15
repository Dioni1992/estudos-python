import time
import pygame
import random
import math

for contagem in range(10, -1, -1):
    time.sleep(1)
    print(contagem)

pygame.init()

tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Feliz Ano Novo!')

# Cria as partículas
fogos = []

for i in range(100):
    angulo = random.uniform(0, math.pi * 2)
    velocidade = random.uniform(2, 6)

    x = 400
    y = 300

    velocidade_x = math.cos(angulo) * velocidade
    velocidade_y = math.sin(angulo) * velocidade

    cor = (
        random.randint(100, 255),
        random.randint(100, 255),
        random.randint(100, 255)
    )

    fogos.append([x, y, velocidade_x, velocidade_y, cor])

rodando = True

while rodando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    tela.fill((0, 0, 0))

    for fogo in fogos:

        fogo[0] += fogo[2]
        fogo[1] += fogo[3]

        pygame.draw.circle(
            tela,
            fogo[4],
            (int(fogo[0]), int(fogo[1])),
            3
        )

    pygame.display.update()

    time.sleep(0.02)

pygame.quit()
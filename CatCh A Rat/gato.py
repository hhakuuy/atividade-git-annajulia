import pygame
import sys

# Inicializa o Pygame
pygame.init()

# Tamanho da janela
WIDTH, HEIGHT = 500, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gatinho Andando 🐱")

# Carrega a imagem do gatinho
cat_image = pygame.image.load("gatinho.png").convert_alpha()
cat_image = pygame.transform.scale(cat_image, (128, 128))  # Ajusta o tamanho

# Posição inicial
x = WIDTH // 2
y = HEIGHT // 2

# Velocidade de movimento
speed = 5

# Loop principal
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movimento com teclas
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed

    # Limpa a tela e desenha o gatinho
    screen.fill((60, 60, 60))  # Fundo escuro
    screen.blit(cat_image, (x, y))
    pygame.display.flip()
    clock.tick(60)

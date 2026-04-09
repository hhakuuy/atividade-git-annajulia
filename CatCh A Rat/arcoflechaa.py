import pygame
import sys

# Inicializa o pygame
pygame.init()
pygame.mixer.init()

# Configurações da tela
LARGURA, ALTURA = 1000, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("🎯 Gatinho Arqueiro na Floresta 🐱🌲")

# FPS
clock = pygame.time.Clock()

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERDE = (34, 139, 34)
MARROM = (139, 69, 19)
VERMELHO = (200, 0, 0)
CINZA = (180, 180, 180)

# Criando imagens direto no código (sem PNG)
def criar_gato():
    surf = pygame.Surface((80, 80), pygame.SRCALPHA)
    pygame.draw.rect(surf, CINZA, (10, 20, 60, 50))  # corpo
    pygame.draw.polygon(surf, CINZA, [(10, 20), (25, 0), (40, 20)])  # orelha esq
    pygame.draw.polygon(surf, CINZA, [(40, 20), (55, 0), (70, 20)])  # orelha dir
    pygame.draw.circle(surf, PRETO, (30, 45), 6)  # olho esq
    pygame.draw.circle(surf, PRETO, (50, 45), 6)  # olho dir
    return surf

def criar_flecha():
    surf = pygame.Surface((40, 10), pygame.SRCALPHA)
    pygame.draw.rect(surf, MARROM, (0, 3, 30, 4))  # haste
    pygame.draw.polygon(surf, PRETO, [(30, 0), (40, 5), (30, 10)])  # ponta
    return surf

def criar_alvo():
    surf = pygame.Surface((100, 100), pygame.SRCALPHA)
    pygame.draw.circle(surf, BRANCO, (50, 50), 50)
    pygame.draw.circle(surf, VERMELHO, (50, 50), 35)
    pygame.draw.circle(surf, BRANCO, (50, 50), 20)
    pygame.draw.circle(surf, VERMELHO, (50, 50), 10)
    return surf

def criar_fundo():
    surf = pygame.Surface((LARGURA, ALTURA))
    surf.fill(VERDE)
    for i in range(20):
        pygame.draw.rect(surf, MARROM, (i*50, ALTURA-100, 30, 100))  # troncos
        pygame.draw.circle(surf, VERDE, (i*50+15, ALTURA-120), 40)   # copa
    return surf

# Criar sprites
gato_img = criar_gato()
flecha_img = criar_flecha()
alvo_img = criar_alvo()
fundo = criar_fundo()

# Classe do Arqueiro
class Gato:
    def __init__(self):
        self.x = 100
        self.y = ALTURA // 2
        self.vel = 6

    def desenhar(self):
        tela.blit(gato_img, (self.x, self.y))

# Classe da Flecha
class Flecha:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vel = 12

    def mover(self):
        self.x += self.vel

    def desenhar(self):
        tela.blit(flecha_img, (self.x, self.y))

    def colidiu(self, alvo_rect):
        return pygame.Rect(self.x, self.y, 40, 10).colliderect(alvo_rect)

# Classe do Alvo
class Alvo:
    def __init__(self):
        self.x = LARGURA - 150
        self.y = ALTURA // 2 - 50
        self.direcao = 1
        self.vel = 2

    def mover(self):
        self.y += self.direcao * self.vel
        if self.y <= 100 or self.y >= ALTURA - 200:
            self.direcao *= -1

    def desenhar(self):
        tela.blit(alvo_img, (self.x, self.y))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, 100, 100)

# Tela inicial
def tela_inicial():
    fonte = pygame.font.SysFont("Arial", 50, True)
    rodando = True
    while rodando:
        tela.blit(fundo, (0, 0))
        titulo = fonte.render("🐱🏹 Gatinho Arqueiro 🏹🐱", True, BRANCO)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 200))

        instrucao = pygame.font.SysFont("Arial", 30).render(
            "Pressione ENTER para começar", True, BRANCO)
        tela.blit(instrucao, (LARGURA//2 - instrucao.get_width()//2, 300))

        pygame.display.update()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                rodando = False

# Função principal do jogo
def jogo():
    gato = Gato()
    alvo = Alvo()
    flechas = []
    pontos = 0

    rodando = True
    while rodando:
        clock.tick(60)
        tela.blit(fundo, (0, 0))

        # Eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                if len(flechas) < 5:
                    flechas.append(Flecha(gato.x + 70, gato.y + 35))

        # Movimento do gato
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_UP] and gato.y > 0:
            gato.y -= gato.vel
        if teclas[pygame.K_DOWN] and gato.y < ALTURA - 80:
            gato.y += gato.vel
        if teclas[pygame.K_LEFT] and gato.x > 0:
            gato.x -= gato.vel
        if teclas[pygame.K_RIGHT] and gato.x < LARGURA - 100:
            gato.x += gato.vel

        # Movimento do alvo
        alvo.mover()

        # Atualizar flechas
        for flecha in flechas[:]:
            flecha.mover()
            if flecha.x > LARGURA:
                flechas.remove(flecha)
            elif flecha.colidiu(alvo.get_rect()):
                pontos += 1
                flechas.remove(flecha)

        # Desenhar
        gato.desenhar()
        alvo.desenhar()
        for flecha in flechas:
            flecha.desenhar()

        # Placar
        fonte = pygame.font.SysFont("Arial", 30, True)
        texto = fonte.render(f"Pontos: {pontos}", True, BRANCO)
        tela.blit(texto, (20, 20))

        pygame.display.update()

# Executar
tela_inicial()
jogo()
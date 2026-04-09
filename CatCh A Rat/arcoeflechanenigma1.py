import pygame
import sys

pygame.init()
pygame.mixer.init()

# Tela
LARGURA, ALTURA = 1000, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Gatinho Arqueiro")
clock = pygame.time.Clock()

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERDE = (34, 139, 34)
MARROM = (139, 69, 19)
VERMELHO = (200, 0, 0)
CINZA = (180, 180, 180)

# Perguntas
perguntas = [
    ("Qual grupo pertence à característica 'Fazem fotossíntese'? (animais, fungos ou plantas)", "plantas"),
    ("Qual grupo pertence à característica 'Podem se mover'? (animais, fungos ou plantas)", "animais"),
    ("Qual grupo pertence à característica 'Reproduzem-se por esporos'? (plantas, animais ou fungos)", "fungos"),
]

def exibir_pergunta(pergunta, resposta_correta):
    fonte = pygame.font.SysFont("Arial", 24)
    resposta = ""
    resultado = None
    while True:
        tela.fill((0, 100, 0))
        texto = fonte.render(pergunta, True, BRANCO)
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, ALTURA // 2 - 60))

        pygame.draw.rect(tela, BRANCO, (LARGURA // 2 - 150, ALTURA // 2, 300, 40), 2)
        resposta_render = fonte.render(resposta, True, BRANCO)
        tela.blit(resposta_render, (LARGURA // 2 - 140, ALTURA // 2 + 5))

        if resultado is not None:
            cor = (0, 255, 0) if resultado else (255, 0, 0)
            msg = "✅ Correto!" if resultado else "❌ Incorreto! Tente novamente."
            feedback = fonte.render(msg, True, cor)
            tela.blit(feedback, (LARGURA // 2 - feedback.get_width() // 2, ALTURA // 2 + 60))

        pygame.display.update()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN and resposta:
                    resultado = resposta.lower().strip() == resposta_correta.lower()
                    pygame.time.delay(1000)
                    if resultado:
                        return True
                elif evento.key == pygame.K_BACKSPACE:
                    resposta = resposta[:-1]
                else:
                    resposta += evento.unicode

def criar_gato():
    surf = pygame.Surface((80, 80), pygame.SRCALPHA)
    pygame.draw.rect(surf, CINZA, (10, 20, 60, 50))
    pygame.draw.polygon(surf, CINZA, [(10, 20), (25, 0), (40, 20)])
    pygame.draw.polygon(surf, CINZA, [(40, 20), (55, 0), (70, 20)])
    pygame.draw.circle(surf, PRETO, (30, 45), 6)
    pygame.draw.circle(surf, PRETO, (50, 45), 6)
    return surf

def criar_flecha():
    surf = pygame.Surface((40, 10), pygame.SRCALPHA)
    pygame.draw.rect(surf, MARROM, (0, 3, 30, 4))
    pygame.draw.polygon(surf, PRETO, [(30, 0), (40, 5), (30, 10)])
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
        pygame.draw.rect(surf, MARROM, (i * 50, ALTURA - 100, 30, 100))
        pygame.draw.circle(surf, VERDE, (i * 50 + 15, ALTURA - 120), 40)
    return surf

gato_img = criar_gato()
flecha_img = criar_flecha()
alvo_img = criar_alvo()
fundo = criar_fundo()

class Gato:
    def __init__(self):
        self.x = 100
        self.y = ALTURA // 2
        self.vel = 6
    def desenhar(self):
        tela.blit(gato_img, (self.x, self.y))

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

def jogo():
    gato = Gato()
    alvo = Alvo()
    flechas = []
    pontos = 0
    pergunta_index = 0
    rodando = True
    while rodando:
        clock.tick(60)
        tela.blit(fundo, (0, 0))

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                if len(flechas) < 5:
                    flechas.append(Flecha(gato.x + 70, gato.y + 35))

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_UP] and gato.y > 0:
            gato.y -= gato.vel
        if teclas[pygame.K_DOWN] and gato.y < ALTURA - 80:
            gato.y += gato.vel

        alvo.mover()
        for flecha in flechas[:]:
            flecha.mover()
            if flecha.x > LARGURA:
                flechas.remove(flecha)
            elif flecha.colidiu(alvo.get_rect()):
                pontos += 1
                flechas.remove(flecha)

                if pontos % 10 == 0 and pergunta_index < len(perguntas):
                    pergunta_texto, resposta_correta = perguntas[pergunta_index]
                    if exibir_pergunta(pergunta_texto, resposta_correta):
                        pergunta_index += 1

        if pergunta_index == len(perguntas):
            fonte = pygame.font.SysFont("Arial", 40, True)
            mensagem = fonte.render("🎉 Parabéns! Você respondeu todas as perguntas!", True, (255, 255, 0))
            tela.blit(mensagem, (LARGURA // 2 - mensagem.get_width() // 2, ALTURA // 2))
            pygame.display.update()
            pygame.time.delay(3000)
            rodando = False

        gato.desenhar()
        alvo.desenhar()
        for flecha in flechas:
            flecha.desenhar()

        fonte = pygame.font.SysFont("Arial", 30)
        texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
        tela.blit(texto_pontos, (20, 20))
        pygame.display.update()

jogo()
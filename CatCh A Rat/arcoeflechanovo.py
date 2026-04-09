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
    fonte = pygame.font.SysFont("Times New Roman", 28, True)
    resposta = ""
    resultado = None
    while True:
        tela.fill(PRETO)

        # Moldura dourada
        pygame.draw.rect(tela, (184, 134, 11), (LARGURA // 2 - 320, ALTURA // 2 - 100, 640, 200), 4)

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

def criar_gato_com_arco():
    surf = pygame.Surface((80, 80), pygame.SRCALPHA)

    # Corpo do gato
    pygame.draw.rect(surf, CINZA, (10, 20, 60, 50))
    pygame.draw.polygon(surf, CINZA, [(10, 20), (25, 0), (40, 20)])
    pygame.draw.polygon(surf, CINZA, [(40, 20), (55, 0), (70, 20)])
    pygame.draw.circle(surf, PRETO, (30, 45), 6)
    pygame.draw.circle(surf, PRETO, (50, 45), 6)

    # Arco fixo na mão do gato
    pygame.draw.arc(surf, (184, 134, 11), (5, 10, 40, 60), 3.14 / 2, 3.14 * 1.5, 3)
    pygame.draw.line(surf, PRETO, (25, 10), (25, 70), 1)

    return surf



def criar_alvo():
    surf = pygame.Surface((100, 100), pygame.SRCALPHA)

    # Círculos concêntricos do alvo
    pygame.draw.circle(surf, VERMELHO, (50, 50), 50)
    pygame.draw.circle(surf, BRANCO, (50, 50), 35)
    pygame.draw.circle(surf, VERMELHO, (50, 50), 20)
    pygame.draw.circle(surf, BRANCO, (50, 50), 10)

    # Flecha no centro
    pygame.draw.rect(surf, (80, 80, 80), (48, 0, 4, 50))  # haste da flecha
    pygame.draw.polygon(surf, PRETO, [(48, 0), (52, 0), (50, -10)])  # ponta
    pygame.draw.polygon(surf, (173, 216, 230), [(48, 50), (43, 60), (50, 55)])  # penas esquerda
    pygame.draw.polygon(surf, (173, 216, 230), [(52, 50), (57, 60), (50, 55)])  # penas direita

    return surf

def criar_flecha_pixel():
    surf = pygame.Surface((40, 10), pygame.SRCALPHA)
    pygame.draw.rect(surf, MARROM, (0, 3, 30, 4))  # haste
    pygame.draw.polygon(surf, BRANCO, [(30, 0), (40, 5), (30, 10)])  # ponta branca
    pygame.draw.polygon(surf, CINZA, [(0, 2), (5, 0), (5, 6)])  # penas azuladas
    return surf


def criar_fundo():
    imagem_fundo = pygame.image.load("ddxkac6-ebe2ffce-8080-4ebf-b301-598019f384b0.png").convert()
    imagem_fundo = pygame.transform.scale(imagem_fundo, (LARGURA, ALTURA))
    return imagem_fundo


gato_img = criar_gato_com_arco()
flecha_img = criar_flecha_pixel()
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
    pygame.time.delay(1000)  # Espera 1 segundo

    # Gera confetes
    confetes = []
    for _ in range(100):
        confetes.append({
            'x': random.randint(0, LARGURA),
            'y': random.uniform(-100, 0),
            'vel': random.uniform(2, 5),
            'raio': random.randint(3, 6),
            'cor': random.choice([
                (255, 0, 0), (0, 255, 0), (0, 0, 255),
                (255, 255, 0), (255, 105, 180), (173, 216, 230)
            ])
        })

    # Anima confetes por 3 segundos
    tempo_inicio = pygame.time.get_ticks()
    while pygame.time.get_ticks() - tempo_inicio < 3000:
        tela.blit(fundo, (0, 0))
        gato.desenhar()
        alvo.desenhar()
        fonte = pygame.font.SysFont("Arial", 40, True)
        mensagem = fonte.render("🎉 Parabéns! Você respondeu todas as perguntas!", True, (255, 255, 0))
        tela.blit(mensagem, (LARGURA // 2 - mensagem.get_width() // 2, ALTURA // 2 - 100))
        desenhar_confetes(confetes)
        pygame.display.update()
        clock.tick(60)

    rodando = False

    gato.desenhar()
    alvo.desenhar()
    for flecha in flechas:
            flecha.desenhar()

            Fonte = pygame.font.SysFont("Arial", 30)
    texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    tela.blit(texto_pontos, (20, 20))
    pygame.display.update()

def desenhar_confetes(confetes):
    for confete in confetes:
        confete['y'] += confete['vel']
        pygame.draw.circle(tela, confete['cor'], (confete['x'], int(confete['y'])), confete['raio'])

jogo()
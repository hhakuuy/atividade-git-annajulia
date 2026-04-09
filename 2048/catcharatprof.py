import pygame
import sys
import random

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
DOURADO = (184, 134, 11)

# Perguntas
perguntas = [
    ("Qual grupo pertence à característica 'Fazem fotossíntese'? (animais, fungos ou plantas)", "plantas"),
    ("Qual grupo pertence à característica 'Podem se mover'? (animais, fungos ou plantas)", "animais"),
    ("Qual grupo pertence à característica 'Reproduzem-se por esporos'? (plantas, animais ou fungos)", "fungos"),
]

def exibir_pergunta(pergunta, resposta_correta):
    fonte_pergunta = pygame.font.SysFont("Arial", 24, True)
    fonte_input = pygame.font.SysFont("Arial", 22)
    resposta = ""
    resultado = None
    input_ativo = True
    
    while input_ativo:
        tela.fill(PRETO)

        # Moldura dourada mais elegante
        pygame.draw.rect(tela, DOURADO, (LARGURA // 2 - 350, ALTURA // 2 - 120, 700, 240), 0, 15)
        pygame.draw.rect(tela, (30, 30, 30), (LARGURA // 2 - 345, ALTURA // 2 - 115, 690, 230), 0, 12)

        # Divide a pergunta em linhas se for muito longa
        palavras = pergunta.split()
        linhas = []
        linha_atual = ""
        
        for palavra in palavras:
            teste_linha = linha_atual + " " + palavra if linha_atual else palavra
            if fonte_pergunta.size(teste_linha)[0] < 650:
                linha_atual = teste_linha
            else:
                linhas.append(linha_atual)
                linha_atual = palavra
        if linha_atual:
            linhas.append(linha_atual)

        # Renderiza as linhas da pergunta
        for i, linha in enumerate(linhas):
            texto = fonte_pergunta.render(linha, True, BRANCO)
            tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, ALTURA // 2 - 80 + i * 30))

        # Campo de entrada
        pygame.draw.rect(tela, BRANCO, (LARGURA // 2 - 200, ALTURA // 2 + 20, 400, 45), 2, 8)
        pygame.draw.rect(tela, (50, 50, 50), (LARGURA // 2 - 198, ALTURA // 2 + 22, 396, 41), 0, 6)
        
        resposta_render = fonte_input.render(resposta, True, BRANCO)
        tela.blit(resposta_render, (LARGURA // 2 - 190, ALTURA // 2 + 32))

        # Instrução
        instrucao = fonte_pergunta.render("Pressione ENTER para confirmar", True, (180, 180, 180))
        tela.blit(instrucao, (LARGURA // 2 - instrucao.get_width() // 2, ALTURA // 2 + 80))

        # Feedback
        if resultado is not None:
            cor = (0, 255, 0) if resultado else (255, 0, 0)
            msg = "✅ Correto!" if resultado else "❌ Incorreto! Tente novamente."
            feedback = fonte_pergunta.render(msg, True, cor)
            tela.blit(feedback, (LARGURA // 2 - feedback.get_width() // 2, ALTURA // 2 + 110))

        pygame.display.update()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN and resposta:
                    resultado = resposta.lower().strip() == resposta_correta.lower()
                    if resultado:
                        pygame.time.delay(800)
                        return True
                    else:
                        resposta = ""
                elif evento.key == pygame.K_BACKSPACE:
                    resposta = resposta[:-1]
                elif evento.key != pygame.K_RETURN:
                    resposta += evento.unicode

def carregar_imagem(nome_arquivo, escala=None):
    try:
        imagem = pygame.image.load(nome_arquivo).convert_alpha()
        if escala:
            imagem = pygame.transform.scale(imagem, escala)
        return imagem
    except pygame.error as e:
        print(f"Erro ao carregar imagem {nome_arquivo}: {e}")
        surf = pygame.Surface((100, 100), pygame.SRCALPHA)
        surf.fill((255, 0, 255))
        return surf

# Carregar imagens
fundo = carregar_imagem("Floresta.png", (LARGURA, ALTURA))
gato_img = carregar_imagem("Gato.png", (150, 150))
flecha_img = carregar_imagem("Flecha.png", (70, 70))
alvo_img = carregar_imagem("Alvo.png", (300, 300))

class Gato:
    def __init__(self):
        self.x = 100
        self.y = ALTURA // 2 - 75  # Ajustado para centralizar com a nova altura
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
        flecha_rect = pygame.Rect(self.x, self.y, flecha_img.get_width(), flecha_img.get_height())
        return flecha_rect.colliderect(alvo_rect)

class Alvo:
    def __init__(self):
        # Posição ajustada para ficar mais à esquerda e centralizado verticalmente
        self.x = LARGURA - 450  # Movido para mais perto do centro
        self.y = ALTURA // 2 - 150  # Centralizado considerando o novo tamanho
        self.direcao = 1
        self.vel = 2

    def mover(self):
        self.y += self.direcao * self.vel
        # Limites ajustados para o novo tamanho do alvo
        if self.y <= 50 or self.y >= ALTURA - 350:
            self.direcao *= -1

    def desenhar(self):
        tela.blit(alvo_img, (self.x, self.y))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, alvo_img.get_width(), alvo_img.get_height())

def jogo():
    gato = Gato()
    alvo = Alvo()
    flechas = []
    pontos = 0
    pergunta_index = 0
    rodando = True
    jogo_concluido = False
    
    while rodando:
        clock.tick(60)
        tela.blit(fundo, (0, 0))

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                if len(flechas) < 5:
                    flecha_x = gato.x + gato_img.get_width() - 20
                    flecha_y = gato.y + gato_img.get_height() // 2 - flecha_img.get_height() // 2
                    flechas.append(Flecha(flecha_x, flecha_y))

        if not jogo_concluido:
            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_UP] and gato.y > 0:
                gato.y -= gato.vel
            if teclas[pygame.K_DOWN] and gato.y < ALTURA - gato_img.get_height():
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

            if pergunta_index == len(perguntas) and not jogo_concluido:
                jogo_concluido = True

        # Desenha elementos do jogo
        gato.desenhar()
        alvo.desenhar()
        for flecha in flechas:
            flecha.desenhar()

        # Exibe pontuação com fundo semitransparente
        fonte = pygame.font.SysFont("Arial", 30, True)
        texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
        pygame.draw.rect(tela, (0, 0, 0, 128), (15, 15, texto_pontos.get_width() + 20, 40), 0, 8)
        tela.blit(texto_pontos, (25, 20))
        
        # Tela de vitória
        if jogo_concluido:
            overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            tela.blit(overlay, (0, 0))
            
            fonte_grande = pygame.font.SysFont("Arial", 42, True)
            fonte_pequena = pygame.font.SysFont("Arial", 28)
            
            mensagem = fonte_grande.render("🎉 Parabéns! Missão Concluída!", True, (255, 255, 0))
            tela.blit(mensagem, (LARGURA // 2 - mensagem.get_width() // 2, ALTURA // 2 - 80))
            
            pontuacao_final = fonte_pequena.render(f"Pontuação final: {pontos}", True, BRANCO)
            tela.blit(pontuacao_final, (LARGURA // 2 - pontuacao_final.get_width() // 2, ALTURA // 2 - 20))
            
            instrucao_final = fonte_pequena.render("O jogo será encerrado em 5 segundos...", True, (180, 180, 180))
            tela.blit(instrucao_final, (LARGURA // 2 - instrucao_final.get_width() // 2, ALTURA // 2 + 30))

            for _ in range(80):
                x = random.randint(0, LARGURA)
                y = random.randint(0, ALTURA)
                cor = random.choice([(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 105, 180), (138, 43, 226)])
                pygame.draw.circle(tela, cor, (x, y), random.randint(3, 8))

            pygame.display.update()
            pygame.time.delay(5000)
            rodando = False

        pygame.display.update()

jogo()
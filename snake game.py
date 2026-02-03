# Antes de rodar o código, você precisa instalar a biblioteca (caso ainda não tenha):
# Bash
# ' pip install pygame '

import pygame
import random
import time

# Configurações Iniciais
pygame.init()
largura, altura = 600, 400
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption('Snake Game do Gemini')

# Cores (RGB)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)

# Parâmetros do Jogo
tamanho_celula = 20
relogio = pygame.time.Clock()

def jogar():
    # Posição inicial da cobra
    x, y = largura // 2, altura // 2
    dx, dy = 0, 0
    corpo = [[x, y]]
    comprimento = 1

    # Posição inicial da comida
    comida_x = round(random.randrange(0, largura - tamanho_celula) / 20.0) * 20.0
    comida_y = round(random.randrange(0, altura - tamanho_celula) / 20.0) * 20.0

    fim_de_jogo = False

    while not fim_de_jogo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                quit()
            
            # Movimentação (Evita que a cobra volte sobre si mesma)
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT and dx == 0:
                    dx, dy = -tamanho_celula, 0
                elif evento.key == pygame.K_RIGHT and dx == 0:
                    dx, dy = tamanho_celula, 0
                elif evento.key == pygame.K_UP and dy == 0:
                    dx, dy = 0, -tamanho_celula
                elif evento.key == pygame.K_DOWN and dy == 0:
                    dx, dy = 0, tamanho_celula

        # Atualiza posição da cabeça
        x += dx
        y += dy

        # Colisão com as bordas
        if x < 0 or x >= largura or y < 0 or y >= altura:
            fim_de_jogo = True

        # Lógica do corpo
        cabeca = [x, y]
        corpo.append(cabeca)
        
        if len(corpo) > comprimento:
            del corpo[0]

        # Colisão com o próprio corpo
        for segmento in corpo[:-1]:
            if segmento == cabeca:
                fim_de_jogo = True

        # Comer a comida
        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, largura - tamanho_celula) / 20.0) * 20.0
            comida_y = round(random.randrange(0, altura - tamanho_celula) / 20.0) * 20.0
            comprimento += 1

        # Desenho
        tela.fill(PRETO)
        pygame.draw.rect(tela, VERMELHO, [comida_x, comida_y, tamanho_celula, tamanho_celula])
        
        for parte in corpo:
            pygame.draw.rect(tela, VERDE, [parte[0], parte[1], tamanho_celula, tamanho_celula])

        # Mostrar Pontuação
        fonte = pygame.font.SysFont("Arial", 25)
        score = fonte.render(f"Pontos: {comprimento - 1}", True, BRANCO)
        tela.blit(score, [10, 10])

        pygame.display.update()
        relogio.tick(15) # Velocidade da cobra

    # Tela de Game Over rápida
    tela.fill(PRETO)
    msg = pygame.font.SysFont("Arial", 50).render("GAME OVER", True, VERMELHO)
    tela.blit(msg, [largura//4, altura//3])
    pygame.display.update()
    time.sleep(2)
    jogar()

jogar()
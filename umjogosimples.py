# Um programa simples usando a biblioteca pygame
# Importe e inicialize a biblioteca pygame
import pygame
pygame.init()
# Ajuste o tamanho da tela
screen = pygame.display.set_mode([500, 500])

# Rode até que o usuario peça para sair
running = True
while running:
    # Teste se o usuario clicou o botão de fechar
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Preencha a tela com a cor branca
    screen.fill((255, 255, 255)) # R, G ,B 255, 255, 255

    # Desenhe um circulo sólido de cor azul no centro da tela
    pygame.draw.circle(screen, (0, 0, 0), (250, 250), 60)
    pygame.draw.circle(screen, (0, 0, 0), (200, 200), 25)
    pygame.draw.circle(screen, (0, 0, 0), (300, 200), 25)

    # Atualize o display
    pygame.display.flip()

# Pronto hora de sair
pygame.quit()
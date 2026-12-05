# import o módulo pygame
import pygame
# Importe random para numeros aleatorios
import random
# importa a biblioteca sleep e pega a função sleep
from time  import sleep
# Importe pygame.locals para acessar as coordenadas do teclado
from pygame.locals import (
    RLEACCEL,
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
    K_ESCAPE,
    KEYDOWN,
    QUIT,
)

# Defina o jogador usando a classe pygame.sprite.Sprite
# A surfaze desenhada na tela agora vai ser um atributo do jogador
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super(Player,self).__init__()
        self.surf = pygame.image.load("jet.png").convert()
        self.surf.set_colorkey((255, 255, 255),RLEACCEL)
        self.rect = self.surf.get_rect()
    # Mova o sprite jogador com base nas teclas pressionadas pelo usuario
    def update(self, pressed_keys):
        if pressed_keys[K_UP]:
            self.rect.move_ip(0, -5)
            pra_cima.play()
        if pressed_keys[K_DOWN]:
            self.rect.move_ip(0, 5)
            pra_baixo.play()
        if pressed_keys[K_LEFT]:
            self.rect.move_ip(-5, 0)
        if pressed_keys[K_RIGHT]:
            self.rect.move_ip(5, 0) 

        # Mantenha o jogador dentro da tela do jogo
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top <= 0:
            self.rect.top = 0
        if self.rect.bottom >= SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT            

# Defina o objeto inimigo extendendo (usando) a classe Sprite
# A superficie que voce desenha agora é um atributo do inimigo
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super(Enemy, self).__init__()
        self.surf = pygame.image.load("missile.png").convert()
        self.surf.set_colorkey((255, 255, 255), RLEACCEL)
        self.rect = self.surf.get_rect(
            center =(
                random.randint(SCREEN_WIDTH + 20, SCREEN_WIDTH + 100),
                random.randint(0, SCREEN_HEIGHT),
            )
        )
        self.speed = random.randint(2, 5)
    # Mova o sprite (inimigo) baseado na velocidade
    # Remova o sprite quando ele passa a borda esquerda da tela
    def update(self):
        self.rect.move_ip(- self.speed, 0)
        if self.rect.right < 0:
            self.kill()

# Defina o objeto nuvem (cloud) que usa a classe pygame
# Usa uma imagem para um sprite mais legal
class Cloud(pygame.sprite.Sprite):
    def __init__(self):
        super(Cloud, self).__init__()
        self.surf = pygame.image.load("cloud.png").convert()
        self.surf.set_colorkey((0, 0, 0,), RLEACCEL)
        self.rect = self.surf.get_rect(
            center=(
                random.randint(SCREEN_WIDTH + 20, SCREEN_WIDTH + 100),
                random.randint(0, SCREEN_HEIGHT),
            )
        )
    # Mova a nuvem com velocidade constante
    # Remova a nuvem quando ela passa a borda esquerda da tela
    def update(self):
        self.rect.move_ip(-5, 0)
        if self.rect.right < 0:
            self.kill()

# ajustes para o som.
pygame.mixer.init()

# Inicialize o pygame
pygame.init()

# Ajuste do clock para uma taxa de frames melhor
clock = pygame.time.Clock()

# defina constantes para a altura e a largura da tela
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# crie o objeto da tela
# o tamanho é definido pelas constantes
tela = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Crie um evento personalizado para adicionar um novo inimigo
ADDENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(ADDENEMY, 250)
ADDCLOUD = pygame.USEREVENT + 2
pygame.time.set_timer(ADDCLOUD, 1000)

# Criar um jogador
jogador = Player()

# Crie grupos apra conter os sprites dos inimigos
# inimigos são usados para detectar colisões e atualizar posição
# nuvens são usados para atualização de posição
# all_sprites é para desenhar na tela
enemies = pygame.sprite.Group()
clouds = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
all_sprites.add(jogador)

# carregue e toque a musica de fundo
# fonte daa musica: http://ccmixter.org/files/Apoxode/59262
# License: https://creativecommons.org/licenses/by/3.0/
pygame.mixer.music.load("Apoxode_-_Electric_1.mp3")
pygame.mixer.music.play(loops=-1)

# carregue todos os sons
pra_cima = pygame.mixer.Sound("Rising_putter.ogg")
pra_baixo = pygame.mixer.Sound("Falling_putter.ogg")
colisao = pygame.mixer.Sound("Collision.ogg")

# variavel apra manter o loop do jogo
rodando = True

# Loop principal do jogo
while rodando:
    # veja os eventos na fila dos eventos
    for event in pygame.event.get():
        # O jogador pressionou alguma tecla?
        if event.type == KEYDOWN:
            # Foi a tecla escape? Se sim, pare o loop
            if event.key == K_ESCAPE:
                rodando = False
        # O jogador clicou o botão de fechar a janela? Se sim, pare o loop
        elif event.type == QUIT:
            rodando = False
        # Adiciona um novo inimigo
        elif event.type == ADDENEMY:
            # Cire um novo inimigo e adicione ao grupo e sprites
            new_enemy = Enemy()
            enemies.add(new_enemy)
            all_sprites.add(new_enemy)
        # adiciona uma nova nuvem?
        elif event.type == ADDCLOUD:
            # Crie uma nova nuvem e adicione ao grupo de sprites
            new_cloud = Cloud()
            clouds.add(new_cloud)
            all_sprites.add(new_cloud)



    # Use o conjunto de teclas pressionadas e verifique a entrada do usuario
    pressed_keys = pygame.key.get_pressed()

    # atualizar o jogador
    jogador.update(pressed_keys)

    # Atualize a posição do inimigo e da nuvem
    enemies.update()
    clouds.update()

    # Encha a tela com a cor preta
    tela.fill((136, 206, 250))
    
    # Desenhe todos os sprites - all_sprites
    for entity in all_sprites:
        tela.blit(entity.surf, entity.rect)

    # Verifique se qualquer inimigo colidiu com o jogador
    if pygame.sprite.spritecollideany(jogador, enemies):
        # Se sim, remova o jogador e pare o jogo
        jogador.kill()

        # pare todos os sons e toque o som da colisao
        pra_cima.stop()
        pra_baixo.stop()
        colisao.play()
        sleep(1)
        rodando = False

    pygame.display.flip()

# Garante que programa mantem 30 fps
    clock.tick(30)

# acabou o jogo, podemos sair do mixer
pygame.mixer.music.stop()
pygame.mixer.quit()
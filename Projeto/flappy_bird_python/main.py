import pygame
import random

pygame.init()  # "liga os motores" do Pygame

tela = pygame.display.set_mode((400, 600))  # Definimos a tela
# pygame.display: É o módulo do Pygame responsável por tudo que envolve a janela e a exibição.
# set_mode(): É a função que define o modo de exibição (a resolução do jogo).
# (400, 600): Os valores entre parênteses representam (largura, altura) em pixels.



rodando = True

# Cores
AZUL_CEU = (135, 206, 235)
AMARELO = (255, 255, 0)
VERDE = (0, 200, 0)
VERMELHO = (225, 0, 0)
BRANCO = (225, 225, 225)

# Posição e tamanho do passarinho
passaro_x = 100
passaro_y = 300
tamanho_passaro = 32  # 30 pixels

# Velocidade e gravidade
velocidade_y = 0  # Velocidade inicial que depois vai ser usada para mover o passaro
gravidade = 0.5  # aumenta a velocidade

# Canos
cano_x = 400
cano_largura = 60
cano_altura = random.randint(50, 250)
tamanho_lacuna = 150
cano_baixo_y = cano_altura + tamanho_lacuna  # Lembrese que par ao computador quanto mais para baixo da tela maior o
# eixo Y e portanto ao somar a lacuna mais a altura criamos um espaço para o passarinho

# Y = 0   ┌───────────────────────────┐ ◄── Teto da tela
#         │   Cano de cima (VERDE)    │
#         │   Vai de Y = 0 até Y = 300│
# Y = 300 ├───────────────────────────┤
#         │                           │
#         │   LACUNA (Espaço livre)   │ ◄── 150 pixels de espaço
#         │                           │
# Y = 450 ├───────────────────────────┤ ◄── cano_baixo_y (300 + 150)
#         │   Cano de baixo (VERDE)   │
#         │   Vai de Y = 450 até 600  │
# Y = 600 └───────────────────────────┘ ◄── Chão da tela

# SISTEMA DE PONTUAÇÃO
pontos = 0
passou_cano = False

# Fontes
fonte = pygame.font.SysFont('arial', 30, bold=True)
fonte_instrucao = pygame.font.SysFont('arial', 25)  # para a mensagem menor

# SISTEMA GAME OVER
game_over = False

# Cria e armazena o temporizador na variável relogio. É feito uma única vez, antes de o jogo começar
relogio = pygame.time.Clock()  # Evita o loop rodar na velocidade maxíma que o processador aguenta

# ADIÇÃO DE IMAGENS
# Adição do fundo
fundo_img = pygame.image.load('background-day.png')  # Lê o arquivo e guarda na variavel
fundo_img = pygame.transform.scale(fundo_img, (400, 600))  # Redimenciona para o tamanho que queremos # O correto é 400, 600, mas fizemos uma gambiara como falei abaixo
# Adição dos canos
cano_baixo_img = pygame.image.load('pipe-green.png')
cano_baixo_img = pygame.transform.scale(cano_baixo_img, (cano_largura, 600))
cano_cima_img = pygame.transform.flip(cano_baixo_img, False, True) # cria uma nova imagem espelhada com base em cano_baixo_img False: Não espelha horizontalmente (esquerda\direita).True: Espelha verticalmente (cima\baixo).
# Adição do passaro e animação
passaro_imgs = [
    pygame.transform.scale(pygame.image.load('yellowbird-downflap.png'), (tamanho_passaro, tamanho_passaro)),
    pygame.transform.scale(pygame.image.load('yellowbird-midflap.png'), (tamanho_passaro, tamanho_passaro)),
    pygame.transform.scale(pygame.image.load('yellowbird-upflap.png'), (tamanho_passaro, tamanho_passaro)),
]
cont_frames = 0
intervalo_frames = 6
indice_sprite = 0
# Adição da base e animação
altura_base = 100
base_img = pygame.image.load('base.png')
base_img = pygame.transform.scale(base_img, (400, altura_base))
base_x = 0
# Adição da tela de inicio do game
tela_inicio_img = pygame.image.load('message.png')
tela_inicio_img = pygame.transform.scale(tela_inicio_img, (180, 267))
# Adição da imagem de game over
game_over_img = pygame.image.load('gameover.png')
game_over_img = pygame.transform.scale(game_over_img, (220, 50))

# Pausa do inicio do game
jogo_iniciado = False

# SONS
# INICIALIZAÇÃO DE ÁUDIO E EFEITOS SONOROS
pygame.mixer.init()
som_ponto = pygame.mixer.Sound('point.wav')  # Carrega o son do ponto
som_ponto.set_volume(0.5)

som_pulo = pygame.mixer.Sound('wing.wav')

som_colicao = pygame.mixer.Sound('hit.wav')

# Adição do Recorde
try:
    with open('score_jogador.txt', 'r', encoding='utf-8') as arquivo:
        recorde = int(arquivo.read().strip())
except (FileNotFoundError, ValueError):
    recorde = 0

while rodando:
    tela.blit(fundo_img, (0, 0))  # Trocamos o tela.fill(AZUL_CEU) pela imagem # Obs. Gambiarra para não aparecer o fundo falso

    # Captura eventos
    for event in pygame.event.get():  # Pergunta ao sistema: "O que o jogador fez desde o último quadro (1/60 de segundo atrás)
        # e Devolve uma lista com todas essas ações organizadas em ordem cronológica e limpa a fila no sistema para o próximo quadro.

        #  event: : Um "evento" é qualquer ação externa feita pelo jogador
        #  get(): Significa "pegar/capturar". Essa função pega uma lista de todas as ações que o jogador fez desde o último quadro.
        #  for event in pygame.event.get():: Lê essa lista ação por ação para você decidir o que fazer com cada uma.

        if event.type == pygame.KEYDOWN:  # Type é o tipo do evento
            if event.key == pygame.K_SPACE:  # key guarda a tecla especifica precionada

                if not jogo_iniciado:  # Se eu aperta espaço e jogo não iniciado
                    jogo_iniciado = True
                    velocidade_y = -8  # para o usuário não dar 2 cliques fazemos automático
                    som_pulo.play()

                elif not game_over:  # Se a partida já está rolando, qualquer tecla ESPAÇO aciona um pulo normal.
                    velocidade_y = - 8
                    som_pulo.play()

                else:
                    # REINICIAR O JOGO
                    passaro_y = 300
                    velocidade_y = 0
                    cano_x = 400
                    cano_altura = random.randint(50, 250)
                    cano_baixo_y = cano_altura + tamanho_lacuna
                    pontos = 0
                    passou_cano = False
                    game_over = False
                    base_x = 0
                    jogo_iniciado = False

        if event.type == pygame.QUIT:  # pygame.QUIT é uma constante em maiúsculas e não uma função.
            # pygame.quit() -> É o oposto do init(). Quando o loop do jogo encerra, essa linha desliga os módulos do
            # Pygame e libera a memória do seu computador de forma limpa.
            rodando = False
            # No Pygame, quando você altera posições ou desenha algo, o computador processa pega o que foi processado e
            # atualiza a imagem visível na tela para o jogador.

    # Se o jogo não for iniciado o jogo só ignora os blocos de gravidade e movimentação e para
    if jogo_iniciado and not game_over:
        velocidade_y += gravidade  # Através da soma da gravidade a velocidade aumenta a cada quadro do game, 60 frames
        passaro_y += velocidade_y  # Posição atualizada do passaro
        cano_x -= 3  # Faz o cano se aproxímar  do pássaro e sumir na borda
        base_x -= 3

        if base_x <= -400:  # Quando a primeira base sai totalmente da tela (400px)...
            base_x = 0

        # COLISSÃO CANOS

        # Como funciona o pygame.Rect
        # A classe pygame.Rect(X, Y, Largura, Altura) cria um objeto geométrico invisível. Ele não desenha nada na tela
        # por si só, mas calcula internamente as 4 bordas da caixa:

        # top = 300 (Y)
        #              ┌───────────────┐
        #              │               │
        #  left = 100  │   PASSARINHO  │  right = 130 (100 + 30)
        #  (X)         │               │
        #              └───────────────┘
        #                bottom = 330 (300 + 30)
        # ------------------------------------------------------------
        # Com funciona a checagem
        # (0,0) TETO DA TELA (Y = 0)
        #  ┌─────────────────────────────────────────────────────────┐
        #  │                                                         │
        #  │  ┌───────────────────────┐ ◄── rect_cano_cima           │
        #  │  │   CANO DE CIMA        │     (cano_x, 0,          │
        #  │  │   (VERDE)             │      cano_largura,           │
        #  │  └───────────────────────┘      cano_altura)            │
        #  │  Y = cano_altura                                        │
        #  │ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ │
        #  │         LACUNA (150px de espaço livre)                  │
        #  │                                                         │
        #  │         ┌──────────┐ ◄────── rect_passaro               │
        #  │         │ PASSARO  │         (passaro_x, passaro_y,     │
        #  │         └──────────┘          tamanho, tamanho)         │
        #  │ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ │
        #  │  Y = cano_baixo_y                                       │
        #  │  ┌───────────────────────┐ ◄── rect_cano_baixo          │
        #  │  │   CANO DE BAIXO       │     (cano_x, cano_baixo_y,  │
        #  │  │   (VERDE)             │      cano_largura, 600)      │
        #  │  └───────────────────────┘                              │
        #  │                                                         │
        #  └─────────────────────────────────────────────────────────┘
        # (0,600) CHÃO DA TELA (Y = 600)
        rect_passaro = pygame.Rect(passaro_x, passaro_y, tamanho_passaro, tamanho_passaro)
        rect_cano_cima = pygame.Rect(cano_x, 0, cano_largura, cano_altura)
        rect_cano_baixo = pygame.Rect(cano_x, cano_baixo_y, cano_largura, 600)

        # COLISÃO COM OS CANOS
        if rect_passaro.colliderect(rect_cano_cima) or rect_passaro.colliderect(rect_cano_baixo):
            if not game_over:
                som_colicao.play()
            game_over = True

        # COLISSÃO CHÃO TETO
        # Y = 0  ── TETO DA TELA ────────────────────────────────── (Limite: passaro_y <= 0)
        #        │  ┌──────────┐ ◄── Cabeça do passarinho passou do teto
        #        │  └──────────┘
        #        │
        #        │         ┌──────────┐ ◄── Voando com segurança
        #        │         └──────────┘     (0 < passaro_y < 570)
        #        │
        # Y = 570│  ┌──────────┐
        #        │  │ PASSARO  │ ◄── Pé do passarinho toca a linha do chão
        # Y = 600── CHÃO DA TELA ────────────────────────────────── (Limite: passaro_y >= 570)
        if passaro_y <= 0 or passaro_y >= (600 - altura_base) - tamanho_passaro:  # A borda inferior (pés) do passarinho fica em passaro_y + tamanho_passaro.
            # Para o pé tocar o chão em $Y = 600$, a cabeça (passaro_y) precisa estar em $600 - 30 = 570
            # rodando = False
            if not game_over:
                som_colicao.play()
            game_over = True
        # CÁLCULO DO LIMITE DO CHÃO:
        # (0,0) TETO DA TELA (Y = 0)
        #  ┌─────────────────────────────────────────┐ ◄── Teto (passaro_y <= 0)
        #  │                                         │
        #  │         ┌──────────┐ ◄── passaro_y      │
        #  │         │ PASSARO  │                    │
        #  │         └──────────┘ ◄── Pés do pássaro │ (passaro_y + tamanho_passaro)
        #  │                                         │
        #  │ Y = 468 (600 - 100 - 32)                │ ◄── Limite máximo da cabeça!
        # ═╞═════════════════════════════════════════╡ ◄── Y = 500 (Topo do chão: 600 - 100)
        #  │             BASE / CHÃO                 │
        #  │             (Altura: 100px)             │
        #  └─────────────────────────────────────────┘
        # (0,600) CHÃO DA TELA (Y = 600)

        # FÓRMULA: 600 (tela) - altura_base (100) - tamanho_passaro (32) = 468
        # Se passaro_y passar de 468, os pés entram na grama -> Game Over!

        # Define aleatoriamente o tamanho dos canos
        if cano_x < -cano_largura:  # Garante que o cano andou 60 pixels inteiro para fora da tela
            cano_x = 400
            cano_altura = random.randint(50, 250)
            cano_baixo_y = cano_altura + tamanho_lacuna
            passou_cano = False  # Faz com que o novo cano seja Falso em relação a se o passarinho passou ou não
            # ESTADO INICIAL:
            # passou_cano = False  (O carimbo está em branco)
            #
            # ─────────────────────────────────────────────────────────────────
            # QUADRO 1: O cano ainda está vindo
            # cano_x = 200 | passaro_x = 100
            #
            # 1. cano_x < passaro_x? ──► 200 < 100?  (False)
            # 2. Resultado: O 'if' NÃO entra.
            # ─────────────────────────────────────────────────────────────────
            #                                │
            #                                ▼
            # ─────────────────────────────────────────────────────────────────
            # QUADRO 2: O cano ACABOU de cruzar o passarinho (Exato momento)
            # cano_x = 90 | passaro_x = 100
            #
            # 1. cano_x < passaro_x?  ──► 90 < 100?   (True)
            # 2. not passou_cano?    ──► not False?   (True)
            #
            # 3. Resultado: True AND True ──► ENTRA NO IF!
            #    - Ganha +1 ponto!
            #    - Mudamos: passou_cano = True  (Carimbamos: "PONTO JÁ COMPUTADO!")
            # ─────────────────────────────────────────────────────────────────
            #                                │
            #                                ▼
            # ─────────────────────────────────────────────────────────────────
            # QUADRO 3: 1/60 de segundo depois (O MESMO CANO continua atrás)
            # cano_x = 87 | passaro_x = 100
            #
            # 1. cano_x < passaro_x?  ──► 87 < 100?   (True)
            # 2. not passou_cano?    ──► not True?    (False) ◄── A trava atua aqui!
            #
            # 3. Resultado: True AND False ──► NÃO ENTRA NO IF!
            #    - O placar NÃO é somado novamente.
            # ─────────────────────────────────────────────────────────────────
            #                                │
            #                                ▼
            # ─────────────────────────────────────────────────────────────────
            # QUADRO 200: O cano sai da tela e reseta na direita (X = 400)
            #
            # 1. No reset do cano, limpamos o carimbo: passou_cano = False
            # 2. Tudo se repete para o PRÓXIMO cano!
            # ─────────────────────────────────────────────────────────────────

        # SISTEMA DE PONTUÇÃO: Checa se a frente do cano passou o passarinho
        if cano_x < passaro_x and not passou_cano:
            pontos += 1
            passou_cano = True
            som_ponto.play()
            if pontos > recorde:
                recorde = pontos
                with open('score_jogador.txt', 'w', encoding='utf-8') as arquivo:
                    arquivo.write(str(recorde))



        # Adicionando a base


        # Adiciona o passarinho
    cont_frames += 1
    if cont_frames >= intervalo_frames:
        indice_sprite = (indice_sprite + 1) % len(passaro_imgs)

        cont_frames = 0
    passaro_atual = passaro_imgs[indice_sprite]

    # Multiplicamos por -3 para inverter o sinal (velocidade negativa = subir = ângulo positivo)
    angulo = velocidade_y * -3
    # Limita o ângulo entre -80° (caído) e +25° (subindo)
    angulo = max(-80, min(angulo, 25))

    # Cria a imagem rotacionada

    # Pega a imagem original do pássaro (passaro_atual) e gera uma nova imagem inclinada no grau especificado pela
    # variável angulo.
    passaro_rotacionado = pygame.transform.rotate(passaro_atual, angulo)

    # Recalcula o centro da imagem para que a rotação aconteça sem "tremer" a posição
    #             O centrer criar o retangulo e possiciona  (centro do passarinhoo           ,
    rect_rotacionado = passaro_rotacionado.get_rect(center=(passaro_x + tamanho_passaro // 2, passaro_y + tamanho_passaro // 2))  # O que isso faz? e o porque de cada posição
    # Desenha a imagem rotacionada na tela
    tela.blit(passaro_rotacionado, rect_rotacionado)


    tela.blit(cano_cima_img, (cano_x, cano_altura - 600))  # Responsável mostrar o cano e sua posição
    tela.blit(cano_baixo_img, (cano_x, cano_baixo_y))

    tela.blit(base_img, (base_x, (600 - altura_base)))
    tela.blit(base_img, (base_x + 400, (600 - altura_base)))  # Posição da base no eixo X, + o tamanho da tela para
    # ela ficar fora da tela e a posição de onde o pygame começa a desenhar a img, nesse caso precisamos dela no ponto
    # 500 já que no 600 não veriamos ela
    # SISTEMA PONTUAÇÃO: Mostrar a pontuação na tela
    # Renderiza a imagem do texto (Texto, Anti-aliasing, Cor)
    texto_pontos = fonte.render(f'{pontos}', True, (255, 255, 255))
    # Desenha na tela informando a imagem e a posição (X, Y)
    tela.blit(texto_pontos, (350, 20))


    texto_recorde = fonte.render(f'máx:{recorde}', True, (255, 255, 255))
    tela.blit(texto_recorde, (20, 20))

    # A altura onde o cano de baixo começa ($Y$) depende da altura do cano de cima e do tamanho da lacuna:
    if not jogo_iniciado:
        rect_img_inicio = tela_inicio_img.get_rect(center=(200, 250))
        tela.blit(tela_inicio_img, rect_img_inicio)

    # Tela de game over
    if game_over:
        rect_img_game_over = game_over_img.get_rect(center=(200, 200))  # O Pygame calcula a largura da imagem, divide por 2 e coloca o centro exato no ponto $X=200$
        tela.blit(game_over_img, rect_img_game_over)

        texto_reiniciar = fonte_instrucao.render('Pressione ESPACO para continuar', True, BRANCO)
        # Centraliza o texto
        rect_reiniciar = texto_reiniciar.get_rect(center=(200, 260))
        # (X=0) ────────────────────────── X=200 ────────────────────────── (X=400)
        #  │                                │                                │
        #  │                        ┌───────┴───────┐                        │
        #  │                        │   GAME OVER   │ Y = 250                │
        #  │                        └───────┬───────┘                        │
        #  │                                │                                │
        #  │                   ┌────────────┴────────────┐                   │
        #  │                   │ Pressione ESPAÇO para...│ Y = 300           │
        #  │                   └────────────┬────────────┘                   │
        #  │                                │                                │
        # Sombra preta para dar leitura mesmo em cima do cano
        texto_sombra = fonte_instrucao.render('Pressione ESPACO para continuar', True, (0, 0, 0))
        rect_sombra = texto_sombra.get_rect(center=(202, 262))


        # Onde escrever e posição e colcoar a sobra
        tela.blit(texto_sombra, rect_sombra)
        tela.blit(texto_reiniciar, rect_reiniciar)

    pygame.display.update()
    relogio.tick(60)
pygame.quit()

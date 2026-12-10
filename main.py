# Arquivo principal: laço do jogo, telas e regras
import pygame as py
from jogador import Jogador
from labirinto import gerar_paredes, desenhar_paredes, mapa2
from coletaveis import Coletavel
from configuracoes import *
from escuridao import criar_vinheta
from hud import HUD

#Inicializa a janela do jogo 
py.init()

#Efeito vinheta de escurecimento do mapa
vinheta = criar_vinheta(1200, 600, 130, escuridao) #o ultimo valor é o tanto que o mapa fica escuro!!!!

tela = py.display.set_mode((1200, 600))
py.display.set_caption("Byte: O Resgate do Papai Noel") 

#Variações de tamanho do mapa e adaptação para zoom no personagem
mundo = py.Surface((1300, 600))           # o mapa inteiro
visao = py.Surface((1200 // ZOOM, 600 // ZOOM))   # o pedaço que aparece

#Tempo, HUD, Jogador e paredes
relogio = py.time.Clock()

hud = HUD()
tempo_restante = TEMPO_DE_VIDA
acumulador_ms = 0
ms = 0
byte = Jogador()
paredes = gerar_paredes()

faixa = py.image.load("assets/parede.png").convert_alpha() # carrega a tira com os 4 blocos
variantes = [faixa.subsurface((i * 6, 0, 6, 6)) for i in range(4)] # corta a tira em 4 blocos de 6 x 6

chao = py.image.load("assets/chao.png").convert() # carrega o piso de gelo
def criar_cenario(paredes):
    cenario = py.Surface((1300, 600))

    # Preenche o cenário com o chão
    for y in range(0, 600, 12):
        for x in range(0, 1300, 12):
            cenario.blit(chao, (x, y))

    # Desenha as paredes
    for parede in paredes:
        indice = (parede.x // 6 + parede.y // 6) % 4
        cenario.blit(variantes[indice], parede.topleft)

    return cenario

cenario = criar_cenario(paredes)

#adiciona os coletáveis no labirinto e faz a contagem 
coletaveis = [
    Coletavel(434, 208, "luzes"),
    Coletavel(146, 340, "luzes"),
    Coletavel(836, 154, "luzes"),
    Coletavel(815, 409, "luzes"),
    Coletavel(290, 88, "relogio"),
    Coletavel(146, 424, "relogio"),
    Coletavel(1046, 196, "relogio"),
    Coletavel(1082, 328, "relogio"),
    Coletavel(300, 275, "chave"),
    Coletavel(895, 275, "papai_noel"),
]

contagem = {
    "luzes": 0,
    "relogio": 0,
    "chave": 0
}

totais = {
    "luzes": sum(item.tipo == "luzes" for item in coletaveis),
    "relogio": sum(item.tipo == "relogio" for item in coletaveis),
    "chave": sum(item.tipo == "chave" for item in coletaveis) 
}

#TELAS, MÚSICA E ESTADO INICIAL
executando = True

imagem_inicial = py.image.load("assets/tela_inicial.png").convert()
estado = "inicial"
imagem_historia = py.image.load("assets/tela_historia.png").convert()
imagem_vitoria = py.image.load("assets/tela_vitoria.png").convert()
imagem_morte = py.image.load("assets/tela_game_over.png").convert()
py.mixer.music.load("assets/musica_labirinto.wav")
py.mixer.music.set_volume(0.5)

#pisca pisca acende o mapa
tempo_luz = 0

#Laço principal do jogo 
while executando:
#Eventos (fechar, ENTER, ESC)
    for evento in py.event.get():
        if evento.type == py.QUIT:
            executando = False    
        if evento.type == py.KEYDOWN:
            if evento.key == py.K_RETURN:
                if estado == "inicial":
                    estado = "historia"
                elif estado == "historia":
                    estado = "jogando"
                    py.mixer.music.play(-1)
                elif estado == "vitoria" or estado == "morte":
                    # Reinicia a partida
                    tempo_restante = TEMPO_DE_VIDA
                    acumulador_ms = 0
                    tempo_luz = 0
                    byte = Jogador()
                    paredes = gerar_paredes()
                    cenario = criar_cenario(paredes)
                    for item in coletaveis:
                        item.coletado = False
                    for tipo in contagem:
                        contagem[tipo] = 0
                    estado = "jogando"
            elif evento.key == py.K_ESCAPE:
                executando = False
                    
    teclas = py.key.get_pressed()
    if estado == "inicial":
        tela.blit(imagem_inicial, (0, 0))
    elif estado == "historia":
        tela.blit(imagem_historia, (0, 0))
    elif estado == "vitoria":
        tela.blit(imagem_vitoria, (0, 0))
    elif estado == "morte":
        tela.blit(imagem_morte, (0, 0))
    elif estado == "jogando":
        #Contagem do tempo restante
        if tempo_restante > 0:
            acumulador_ms += ms
            if acumulador_ms >= 1000:
                tempo_restante -= 1
                acumulador_ms -= 1000
        if tempo_restante <= 0 and byte.vivo:
            byte.morrer()
            estado = "morte"
            py.mixer.music.stop()
            print("byte faliceu ;=;")

        if byte.vivo:
            byte.mover(teclas, paredes)
            for item in coletaveis:
                if item.verificacao_coleta(byte):
                    print(item.tipo, "coletado!")

                    if item.tipo in contagem:
                        contagem[item.tipo] += 1

                    if item.tipo == "papai_noel":
                        estado = "vitoria"

                    if item.tipo == "chave":
                        paredes = gerar_paredes(mapa2)
                        cenario = criar_cenario(paredes)
                        print("MAPA 2 ATIVADO!") 

                    # adicionar o tempo extra do coletável 
                    if item.tipo == "relogio":
                        tempo_restante += 10
                        print("+10 segundos!")

                    if item.tipo == "luzes":
                        tempo_luz = DURACAO_LUZ

        mundo.blit(cenario, (0, 0))

        for item in coletaveis:
            item.desenhar(mundo)
        byte.desenhar(mundo)

        visao.fill((0, 0, 0))
        visao.blit(mundo, (visao.get_width() // 2 - byte.rect.centerx,
                           visao.get_height() // 2 - byte.rect.centery))
        tela.blit(py.transform.scale(visao, tela.get_size()), (0, 0))
        #Escuridão e Pisca-pisca
        if tempo_luz > 0:
            tempo_luz -= ms  
        else:
            tela.blit(vinheta, (0, 0), special_flags=py.BLEND_RGB_MULT)

        hud.desenhar(tela, tempo_restante, contagem, totais)
    py.display.flip()

    ms = relogio.tick(60)

py.quit()

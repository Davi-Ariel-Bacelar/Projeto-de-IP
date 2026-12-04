#classe Jogo
import pygame as py

from jogador import Jogador
from labirinto import gerar_paredes, desenhar_paredes
from coletaveis import Coletavel

py.init()

tela = py.display.set_mode((1200, 600))
py.display.set_caption("Byte - Teste do Jogador")

relogio = py.time.Clock()

byte = Jogador()
paredes = gerar_paredes()
coletaveis = [
    Coletavel(140, 124, "luzes"),
    Coletavel(254, 196, "luzes"),
    Coletavel(752, 124, "luzes"),
    Coletavel(932, 196, "luzes"),
    Coletavel(434, 292, "relogio"),
    Coletavel(170, 460, "relogio"),
    Coletavel(1076, 292, "relogio"),
    Coletavel(794, 460, "relogio"),
    Coletavel(494, 502, "chave"),
    Coletavel(1034, 502, "chave")
]
executando = True


while executando:

    for evento in py.event.get():
        if evento.type == py.QUIT:
            executando = False

    teclas = py.key.get_pressed()

    byte.mover(teclas, paredes)
    for item in coletaveis:
        if item.verificacao_coleta(byte):
            print(item.tipo, "coletado!")

    tela.fill((0, 0, 0))
    desenhar_paredes(tela, paredes)
    byte.desenhar(tela)
    for item in coletaveis:
        item.desenhar(tela)

    py.display.flip()

    relogio.tick(60)

py.quit()

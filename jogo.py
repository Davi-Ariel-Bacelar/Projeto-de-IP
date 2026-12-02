#classe Jogo
import pygame as py

from jogador import Jogador
from labirinto import gerar_paredes, desenhar_paredes

py.init()

tela = py.display.set_mode((1200, 600))
py.display.set_caption("Byte - Teste do Jogador")

relogio = py.time.Clock()

byte = Jogador()
paredes = gerar_paredes()

executando = True


while executando:

    for evento in py.event.get():
        if evento.type == py.QUIT:
            executando = False

    teclas = py.key.get_pressed()

    byte.mover(teclas, paredes)

    tela.fill((0, 0, 0))
    desenhar_paredes(tela, paredes)
    byte.desenhar(tela)

    py.display.flip()

    relogio.tick(60)

py.quit()

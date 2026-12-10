#classe Escuridao: Efeito de vinheta com um circulo de luz no centro da tela
import pygame as py
def criar_vinheta(largura, altura, raio, escuro=170):
    vinheta = py.Surface((largura, altura))
    c = 255 - escuro
    vinheta.fill((c, c, c))                     # escuridão fora da luz
    centro = (largura // 2, altura // 2)
    #circulos concêntricos de cinza, mais escuro no centro e mais claro na borda
    for r in range(raio, 0, -2):
        cinza = 255 - int(escuro * (r / raio) ** 2)         
        py.draw.circle(vinheta, ((cinza, cinza, cinza)), centro, r)
    return vinheta

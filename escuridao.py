#classe Escuridao
import pygame as py
def criar_vinheta(largura, altura, raio, escuro=170):
    vinheta = py.Surface((largura, altura), py.SRCALPHA)
    vinheta.fill((0, 0, 0, escuro))                      # escuridão fora da luz
    centro = (largura // 2, altura // 2)
    for r in range(raio, 0, -2):
        alpha = int(escuro * (r / raio) ** 2)            # 0 no centro, escuro na borda
        py.draw.circle(vinheta, (0, 0, 0, alpha), centro, r)
    return vinheta

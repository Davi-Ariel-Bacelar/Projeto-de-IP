#classe HUD

import pygame as py

class HUD:
  def __init__ (self):
    self.font = py.font.SysFont("Arial", 48)
    self.cor = (255, 255, 255)

  def desenhar (self, tela, tempo_restante):
    texto = self.font.render (str(tempo_restante), True, self.cor)
    tela.blit(texto, (20,20))
#classe HUD

import pygame as py

class HUD:
  def __init__ (self):
    self.font = py.font.SysFont("Arial", 48)
    self.cor = (255, 255, 255)

    self.font_contagem = py.font.SysFont("Arial", 22, bold=True)

    self.sprites = {
      "luzes": py.image.load("assets/luzes.png").convert_alpha(),
      "relogio": py.image.load("assets/relogio.png").convert_alpha(),
      "chave": py.image.load("assets/chave.png").convert_alpha()
    }

    for tipo in self.sprites:
      self.sprites[tipo] = py.transform.scale(
        self.sprites[tipo], (28, 28)
      )

  def desenhar (self, tela, tempo_restante, contagem=None, totais=None):
    texto = self.font.render (str(tempo_restante), True, self.cor)
    tela.blit(texto, (20,20))
    
    if contagem is not None and totais is not None:

      posicoes = {
        "luzes": 250,
        "relogio": 400,
        "chave": 550
      }

      for tipo, x in posicoes.items():
        tela.blit(self.sprites[tipo], (x, 25))

        texto_contagem = self.font_contagem.render(
          f"{contagem[tipo]}/{totais[tipo]}",
          True,
          self.cor
        )

        tela.blit(texto_contagem, (x + 35, 29))


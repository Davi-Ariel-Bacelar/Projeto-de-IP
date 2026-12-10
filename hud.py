#classe HUD: Tempo e contadores na tela

import pygame as py

class HUD:
  def __init__ (self):
    self.font = py.font.SysFont("Arial", 48)
    self.cor = (255, 255, 255)

    self.font_contagem = py.font.SysFont("Arial", 22, bold=True)

    #adicionar contagem dos elementos na tela
    self.sprites = {
      "luzes": py.image.load("assets/luzes.png").convert_alpha(),
      "relogio": py.image.load("assets/relogio.png").convert_alpha(),
      "chave": py.image.load("assets/chave.png").convert_alpha()
    }

    for tipo in self.sprites:
      quadro = self.sprites[tipo].subsurface((0, 0, 16, 16))
      self.sprites[tipo] = py.transform.scale(quadro, (32, 32))

  def desenhar (self, tela, tempo_restante, contagem=None, totais=None):
    #Fundo e borda do painel 
    painel = (10, 10, 640, 70)
    py.draw.rect(tela, (8, 16, 42), painel, border_radius=12)
    py.draw.rect(tela, (224, 181, 58), painel, 3, border_radius=12)
    texto = self.font.render (str(tempo_restante), True, self.cor)
    tela.blit(texto, (20,20))

    #Contadores (coletados/total) de luzes, relogio e chave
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


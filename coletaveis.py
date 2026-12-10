#Coletavel: Relogio, PiscaPisca, Chave e Papai Noel
import pygame as py

class Coletavel:
    def __init__(self, x, y, tipo):
        self.x = x
        self.y = y
        self.tipo = tipo 

        self.largura = 16
        self.altura = 15

        self.rect = py.Rect(self.x, self.y, self.largura,self.altura)
        #Carrega os quadros dos itens coletáveis
        folha = py.image.load(f"assets/{self.tipo}.png").convert_alpha()
        self.quadros = [folha.subsurface((0, 0, 16, 16)), folha.subsurface((16, 0, 16, 16))]
        self.coletado= False

    #Só desenhao o coletável se ele não tiver sido coletado
    def desenhar(self, tela):
        if not self.coletado:
            tela.blit(self.quadros[0], self.rect.topleft)
            
    #verifica a colisão entre o jogador e o coletável        
    def verificacao_coleta(self, jogador):
        if  not self.coletado and self.rect.colliderect(jogador.rect):
            self.coletado = True 
            return True 

        return False        
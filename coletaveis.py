#Coletavel, Relogio, PiscaPisca, Chave, Presente
import pygame as py

class Coletavel:
    def __init__(self, x, y, tipo):
        self.x = x
        self.y = y
        self.tipo = tipo 

        self.largura = 16
        self.altura = 15

        self.rect = py.Rect(self.x, self.y, self.largura,self.altura)
        folha = py.image.load(f"assets/{self.tipo}.png").convert_alpha()
        self.quadros = [folha.subsurface((0, 0, 16, 16)), folha.subsurface((16, 0, 16, 16))]
        self.coletado= False

        if self.tipo == "luzes":
            self.cor = (255, 194, 34)
        
        elif self.tipo == "relogio":
            self.cor = (101, 67, 33)
        
        elif self.tipo == "chave":
            self.cor = (211, 211, 211)
        
    def desenhar(self, tela):
        if not self.coletado:
            tela.blit(self.quadros[0], self.rect.topleft)
            
    def verificacao_coleta(self, jogador):
        if  not self.coletado and self.rect.colliderect(jogador.rect):
            self.coletado = True 
            return True 

        return False        
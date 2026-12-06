#classe Jogador (o Byte)
import pygame as py

class Jogador:
    def __init__(self,x=599,y=275):
        self.x = x 
        self.y = y

 
        self.largura = 15
        self.altura = 15

        self.velocidade = 1
        self.rect = py.Rect(
            self.x,
            self.y,
            self.largura,
            self.altura
        )
    
        self.cor = (135,206,250)

    def desenhar(self, tela):
        py.draw.rect(tela, self.cor, self.rect)
    
    def mover(self, teclas, paredes):
        dx = 0
        dy = 0

        if teclas[py.K_LEFT]:
            dx -= self.velocidade
        if teclas[py.K_RIGHT]:
            dx += self.velocidade
        
        if teclas[py.K_UP]:
            dy -= self.velocidade
        if teclas[py.K_DOWN]:
            dy += self.velocidade

        self.rect.x += dx

        for parede in paredes:
            if self.rect.colliderect(parede):
                if dx > 0:
                    self.rect.right = parede.left
                elif dx < 0:
                    self.rect.left = parede.right 

        self.rect.y += dy

        for parede in paredes:
            if self.rect.colliderect(parede):
                if dy > 0:
                    self.rect.bottom = parede.top
                elif dy < 0:
                    self.rect.top = parede.bottom               
        
        self.x = self.rect.x
        self.y = self.rect.y

#classe Jogador (o Byte)
class Jogador:
    def __init__(self,x,y,cor):
        self.x = x 
        self.y = y
        self.cor = cor
        self.largura = 60
        self.altura = 60
    
    def desenhar():
        pygame.draw.rect(tela, self.cor, (self.x, self.y, self.largura, self.altura))
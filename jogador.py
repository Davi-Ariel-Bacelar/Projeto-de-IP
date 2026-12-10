#classe Jogador (o Byte): Movimento, colisão e animação 
import pygame as py

class Jogador:
    def __init__(self,x=599,y=275):
        self.x = x 
        self.y = y

 
        self.largura = 15
        self.altura = 15

        self.velocidade = 3
        self.rect = py.Rect(
            self.x,
            self.y,
            self.largura,
            self.altura
        ) 
        folha = py.image.load("assets/byte_sprites.png").convert_alpha() #Recorta os sprites: 4 direções x 3 quadros
        nomes = ["baixo", "esquerda", "direita", "cima"]
        self.quadros = {}
        for linha, nome in enumerate(nomes):
            self.quadros[nome] = []
            for coluna in range(3):
                quadro = folha.subsurface((coluna * 24, linha * 24, 24, 24))
                self.quadros[nome].append(quadro)

        self.direcao = "baixo"
        self.andando = False
        self.contador_anim = 0
        self.vivo = True

    def morrer(self):
        self.vivo = False
        self.andando = False
        self.contador_anim = 0

    def desenhar(self, tela):
        if self.andando:
            indice = 1 + (self.contador_anim // 8) % 2   # alterna entre os quadros 1 e 2
        else:
            indice = 0   # parado
        imagem = self.quadros[self.direcao][indice]
        posicao = imagem.get_rect(center=self.rect.center)
        tela.blit(imagem, posicao)
    

    def mover(self, teclas, paredes):
        if not self.vivo:
            return
        dx = 0
        dy = 0

        if teclas[py.K_LEFT] or teclas[py.K_a]:
            dx -= self.velocidade
        if teclas[py.K_RIGHT] or teclas[py.K_d]:
            dx += self.velocidade
        
        if teclas[py.K_UP] or teclas[py.K_w]:
            dy -= self.velocidade
        if teclas[py.K_DOWN] or teclas[py.K_s]:
            dy += self.velocidade

        # direção e animação
        self.andando = dx != 0 or dy != 0
        if dx > 0:
            self.direcao = "direita"
        elif dx < 0:
            self.direcao = "esquerda"
        elif dy > 0:
            self.direcao = "baixo"
        elif dy < 0:
            self.direcao = "cima"

        if self.andando:
            self.contador_anim += 1
        else:
            self.contador_anim = 0

        #Movimento e colisão no eixo X
        self.rect.x += dx 

        for parede in paredes:
            if self.rect.colliderect(parede):
                if dx > 0:
                    self.rect.right = parede.left
                elif dx < 0:
                    self.rect.left = parede.right 
        #Movimento e colisão no eixo Y
        self.rect.y += dy

        for parede in paredes:
            if self.rect.colliderect(parede):
                if dy > 0:
                    self.rect.bottom = parede.top
                elif dy < 0:
                    self.rect.top = parede.bottom               
        
        self.x = self.rect.x
        self.y = self.rect.y

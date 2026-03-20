from inimigos.fantasma import Fantasma, ModoFantasma
from config import *  #importa todas as config

class Pinky(Fantasma): #a classe Pinky herda da classe fantasma, pinky é um fantasma como seus propios comportamentos
    def __init__(self, linha, coluna, tamanho_celula, pacman, mapa, tela):  
        super().__init__(linha, coluna, tamanho_celula, pacman, mapa, tela)
        self._cor_base = ROSA
        self._cor_atual = self._cor_base #começa a cor com rosa mas pode mudar durante o jogo nesse caso muda para azul
        self._nome = "Pinky"
        self.definir_ponto_dispersao(0, 0) #crepresenta a linha 0 e a coluna 0 no mapa canto superior esquerdo

    @property    #retorna o valor da cor base
    def cor_base(self):
        return self._cor_base

    @cor_base.setter    #permite modificar o valor da cor atual do fantasma
    def cor_base(self, valor):
        self._cor_base = valor

    @property     #retorna a cor atual do fantasma
    def cor_atual(self):
        return self._cor_atual

    @cor_atual.setter   #permite modificar a cor atual do fantsma
    def cor_atual(self, valor):
        self._cor_atual = valor

    @property     #retorna o nome do fantasma 
    def nome(self):
        return self._nome

    @nome.setter     #permite alterar o nome do fantasma
    def nome(self, valor):
        self._nome = valor

    def comportamento_perseguicao(self): #Pinky tenta interceptar o Pac-Man, mirando 4 células à frente dele
        dx, dy = 0, 0 #incializa os deslocamentos horizontais e verticais como 0
        if self.pacman.direcao == (1, 0): # se o pac man esta indo para direita deslocamento horizontal para 4 celulas á frente
            dx = 4
        elif self.pacman.direcao == (-1, 0): # se o pac man esta indo para esquerda deslocamento de 4 células para traz no eixo horizontal
            dx = -4
        elif self.pacman.direcao == (0, -1): #se o pac man esta indo para cima deslocamento de 4 celulas para cima no eixo vertical
            dy = -4
        elif self.pacman.direcao == (0, 1): # se o pac man está indo para baixo desloca 4 celulas para baixo no eixo vertical
            dy = 4

        alvo_linha = self.pacman.linha + dy  #calcula a posição que o Pinky vai tentar alcançar somando a posição atual do Pac-Man com o deslocamento calculado,pela vertical
        alvo_coluna = self.pacman.coluna + dx # calcula a posiçao que o Pinky vai tentar alcançar somando a posição atual do Pac-Man com o deslocamento calculado,pela horizontal

        return (alvo_linha, alvo_coluna) #retorna posição alvo

    def resetar(self): #reseta para a posição inicial,estado inicial
        posicoes_g = self.mapa.encontrar_posicoes_g() #casa dos fantasmas 
        if len(posicoes_g) > 1:
            self.linha, self.coluna = posicoes_g[1] # se a mais de uma posião define a segunda posição G
        self.modo = ModoFantasma.DISPERSO #quando o fantasma vai para o ponto disperso
        self.cor_atual = self.cor_base #restaura a cor, sai da cor azul para a rosa
        self.esta_comestivel = False #o pac man n pode comer o fantasma 

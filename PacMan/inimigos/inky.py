from inimigos.fantasma import Fantasma, ModoFantasma
from config import *

class Inky(Fantasma): #é uma subclasse de Fantasma herda todos os atributos e métodos fantasmas mas adiciona comportamentos específicos
    def __init__(self, linha, coluna, tamanho_celula, pacman, mapa, tela): #inicialaiza oo fantasma usando o contrutor da classe 
        super().__init__(linha, coluna, tamanho_celula, pacman, mapa, tela)
        self._cor_base = CIANO
        self._cor_atual = self._cor_base
        self._nome = "Inky"
        self.definir_ponto_dispersao(len(mapa.matriz) - 1, len(mapa.matriz[0]) - 1) #canto inferior direito do mapa,define o ponto do mapa para onde inky vai fugir quando estiver no modo disperso

    @property
    def cor_base(self): #permite acessar os atributos
        return self._cor_base

    @cor_base.setter
    def cor_base(self, valor):
        self._cor_base = valor

    @property
    def cor_atual(self): #permite acessar os atributos
        return self._cor_atual

    @cor_atual.setter
    def cor_atual(self, valor):
        self._cor_atual = valor

    @property 
    def nome(self): #permite acessar os atributos
        return self._nome

    @nome.setter
    def nome(self, valor):
        self._nome = valor

    def comportamento_perseguicao(self): #Inky usa uma estratégia de emboscada com Blinky

        dx, dy = 0, 0 #inicializa 2 valores para deslocamento horizontal (dx) e vertical (dy) como zero
        if self.pacman.direcao == (1, 0): #uma casa pela direita na direção que o pac ( x aumenta)
            dx = 2
        elif self.pacman.direcao == (-1, 0): ##uma casa pela esquerda na direção que o pac ( x diminui )
            dx = -2
        elif self.pacman.direcao == (0, -1): #uma casa para cima na direcao do pac man ( y diminui)
            dy = -2
        elif self.pacman.direcao == (0, 1): ##uma casa para baixo na direcao do pac man ( y aumenta)
            dy = 2

        ponto_intermediario = (self.pacman.linha + dy, self.pacman.coluna + dx)  #soma o deslocamento vertical a linha do pac-man(dy) e deslocamento horizontal a coluna do pac-man (dx), calcula um ponto intermediário a frente do Pac-Man

        blinky = None
        for fantasma in self.pacman.fantasmas: #percorre todos os fantamasd
            if fantasma.nome == "Blinky": #verifica se o nome do fantasma é blink
                blinky = fantasma #se achou o blink guarda pq o Inky usa a posição do Blink para calcular o alvo
                break

        if blinky:
            vetor_linha = ponto_intermediario[0] - blinky.linha #ponto intermediário está 2 linhas abaixo do blink
            vetor_coluna = ponto_intermediario[1] - blinky.coluna #ponto intermediário esta 3 colunas á direita do Blink

            alvo_linha = ponto_intermediario[0] + vetor_linha #ponto que esta 2 linhas abaixo do ponto intermediário pensa no blink
            alvo_coluna = ponto_intermediario[1] + vetor_coluna #tres colunas a direita do ponto intermediário

            return (alvo_linha, alvo_coluna) #ele retorna a posição final calculando que o Inky deve perseguir no momento

        return (self.pacman.linha, self.pacman.coluna)  #se nao encontrar o blink, inky persegue diretamente o pac-man

    def resetar(self): #reseta para a posição inicial G
        posicoes_g = self.mapa.encontrar_posicoes_g()  #retorna s casa dos fantasmas
        if len(posicoes_g) > 2:  #verifica se tem pelo mneos 3 posições com G
            self.linha, self.coluna = posicoes_g[2]  #terceira posição G
        self.modo = ModoFantasma.DISPERSO #ele para de perseguir e volta para o canto da tela
        self.cor_atual = self.cor_base #restaura a cor isso é util pq ele vai da cor azul quando ele pode ser comido e para voltar cor normal dele
        self.esta_comestivel = False #ve que ele não esta azul comestivel

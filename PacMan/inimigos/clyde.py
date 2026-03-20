from inimigos.fantasma import Fantasma, ModoFantasma
import math #é usada para calcular a distância entre Clyde e o Pac-Man.
from config import * #ta pegando todas as informações importante de configurações

class Clyde(Fantasma): #classe que herda de Fantasma, tem seu propio comportamente 
    def __init__(self, linha, coluna, tamanho_celula, pacman, mapa, tela):
        super().__init__(linha, coluna, tamanho_celula, pacman, mapa, tela)
        self._cor_base = LARANJA
        self._cor_atual = self._cor_base #define a cor atual pode mudar dourante o jogo por exemplo quando ele fica comestível
        self._nome = "Clyde"
        self.definir_ponto_dispersao(len(mapa.matriz) - 1, 0) #canto inferior esquerdo,define o ponto do mapa para onde clyde vai fugir quando estiver no modo disperso
    #permite acessar a cor_base como uma propiedade, sem usar parenteses
    @property #ler valores privados
    def cor_base(self):
        return self._cor_base #retorna a cor padrão do fantasma “laranja”
    #permite ler e alterar a cor_atual como uma propidade modificável 
    @property
    def cor_atual(self):
        return self._cor_atual

    @cor_atual.setter
    def cor_atual(self, valor):
        self._cor_atual = valor
    #retorna o nome do fantasma 
    @property
    def nome(self):
        return self._nome

    def comportamento_perseguicao(self): #persegue se tiver longe, e foge se estiver perto
        distancia = math.sqrt((self.linha - self.pacman.linha) ** 2 + (self.coluna - self.pacman.coluna) ** 2) #fazendo o calculo para ver se o pac man ta perto ou longe 
        if distancia > 8:  #se estiver longe, persegue
            return (self.pacman.linha, self.pacman.coluna)
        else: #se estiver perto, vai para o canto
            return self.ponto_dispersao

    def resetar(self): #reseta para posição inicial,busca no pama todas as posições marcadas com G (a casa dos fantasmas)
        posicoes_g = self.mapa.encontrar_posicoes_g()
        if len(posicoes_g) > 3: # verifica sem tem pelo menos 4 posições com G no pama 
            self.linha, self.coluna = posicoes_g[3]  #qarta posição G, pega a quarta posição da lista posições_g e coloca os valores dela nas variáveis self.linha e self.coluna
        self.modo = ModoFantasma.DISPERSO #define o modo inicial como Disperso,vai para o canto do mapa
        self.cor_atual = self.cor_base #restaura a cor laranja
        self.esta_comestivel = False #define que Clyde não está comestível

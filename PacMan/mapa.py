import pygame
from config import *
from matriz import MAPA_MATRIZ #importa  a matriz que representa o mapa do jogo, onde cada carctere define um tipo de elemento no cenário

class Mapa: #classe reponsavel por represenrar o mapa 
    def __init__(self, matriz=MAPA_MATRIZ): #metodo contrutor, incializa um novo objeto
        self._matriz = matriz #armazena a matriz no atributo privado 
        self._linhas = len(matriz)  #conta o numero de linhas da matriz 
        self._colunas = len(matriz[0])  #conta o numero de colunas da primeira linha 
        self.bolinhas = set() #conjunto de posições de bolonhas normais 
        self._power_pellets = set() #conjunto de posições de bolinhas especiais 
        self._posicao_casa_fantasmas = None #posição onde os fantasmas nascem
        self._posicao_porta_casa = None #conjunto de posições das bolinhas grandes especiais 

        for linha_idx, linha in enumerate(matriz): #percorre a linhas da matriz 
            for col_idx, caractere in enumerate(linha): #percorre as caractres de cada linha  
                if caractere == ".": #se for uma bolinha comun 
                    self._bolinhas.add((linha_idx, col_idx)) #adciona sua posição ao conjutno
                elif caractere == "O": #se for uma bolinha especial 
                    self._power_pellets.add((linha_idx, col_idx)) #adiciona ao conjutno corresponde 
                elif caractere == "C": #casa do fantasmas de traz
                    self._posicao_casa_fantasmas = (linha_idx, col_idx) #armazena a posição 
                elif caractere == "X":#casa do fantasmas de frente 
                    self._posicao_porta_casa = (linha_idx, col_idx) #armazena a posição 

        if self._posicao_casa_fantasmas is None: #se não foi encontrada posição para a casa 
            self._posicao_casa_fantasmas = (15, 9) #define valor padrão
        if self._posicao_porta_casa is None: #se n foi encontrada a porta 
            self._posicao_porta_casa = (15, 8) #define valor padrão 

    @property #acessar a matriz do mapa 
    def matriz(self): #getter para a matriz 
        return self._matriz

    @matriz.setter
    def matriz(self, nova_matriz): # alterar a matriz do mapa 
        self._matriz = nova_matriz
        self._linhas = len(nova_matriz) #atualiza numero de linhas 
        self._colunas = len(nova_matriz[0]) #atualiza numeros de colunas 

    @property
    def linhas(self): #obter o numero de linhas da matriz
        return self._linhas

    @linhas.setter
    def linhas(self, valor): #definir manualmente o numero de linhas 
        self._linhas = valor

    @property
    def colunas(self):
        return self._colunas #obter o numero de colunas da matriz 

    @colunas.setter
    def colunas(self, valor): #definir manualmente o numero de colunas 
        self._colunas = valor

    @property
    def bolinhas(self): #obter o conjunto de posições das bolinhas normal 
        return self._bolinhas

    @bolinhas.setter
    def bolinhas(self, novo_conjunto): #alterat o conjunto de bolinhas 
        self._bolinhas = novo_conjunto 

    @property
    def power_pellets(self): #obter o conjunto de posições das bolinhas magicas 
        return self._power_pellets

    @power_pellets.setter
    def power_pellets(self, novo_conjunto): #alterar as bolinhas magicas 
        self._power_pellets = novo_conjunto

    @property
    def posicao_casa_fantasmas(self): #obter a posição da cada dos fantasmas no mapa 
        return self._posicao_casa_fantasmas

    @posicao_casa_fantasmas.setter
    def posicao_casa_fantasmas(self, nova_posicao): #definir a posição da casa dos fantasmas 
        self._posicao_casa_fantasmas = nova_posicao

    @property
    def posicao_porta_casa(self): #para obter da porta da casa dos fantasmas 
        return self._posicao_porta_casa

    @posicao_porta_casa.setter
    def posicao_porta_casa(self, nova_posicao): #definir a posição da porta dos fantasmas 
        self._posicao_porta_casa = nova_posicao

    def desenhar(self, tela): #metodo que desenha o mapa na tela 
        for linha_idx, linha in enumerate(self._matriz): #para cada linha da matriz  
            for col_idx, caractere in enumerate(linha): #para cada celula da linha 
                x = col_idx * TAMANHO_CELULA #converte indice da coluna para coordenada x em pixels 
                y = linha_idx * TAMANHO_CELULA #convrte indice da linha para coordenada y 

                if caractere == "#": #se for parede 
                    pygame.draw.rect(tela, COR_PAREDE, (x, y, TAMANHO_CELULA, TAMANHO_CELULA)) #desenha parede 
                else:
                    pygame.draw.rect(tela, COR_FUNDO, (x, y, TAMANHO_CELULA, TAMANHO_CELULA)) #desenha fundo 

                if (linha_idx, col_idx) in self._bolinhas: #se tiver bolinha nesse posição 
                    pygame.draw.circle(tela, COR_BOLINHA, (x + TAMANHO_CELULA // 2, y + TAMANHO_CELULA // 2), 4) #desenha bolinha 

                if (linha_idx, col_idx) in self._power_pellets: #se tiver bolinha magica 
                    pygame.draw.circle(tela, COR_POWER_PELLET, (x + TAMANHO_CELULA // 2, y + TAMANHO_CELULA // 2), 6) #desenha bolinha maior 

    def comer_bolinha(self, linha, coluna): #remove a bolinha magica de determina posição 
        self._bolinhas.discard((linha, coluna)) #remover bolinha se tiver 
        self._power_pellets.discard((linha, coluna)) #remover bolinha magica se exisitir 

    def eh_parede(self, linha, coluna): #verifica se uma posição é parede 
        if 0 <= linha < self._linhas and 0 <= coluna < self._colunas: #verifica se esta dentro dos limites 
            return self._matriz[linha][coluna] == "#" #retorna verdade se for parede
        return False #fora do mapa é considerado como parece 
 
    def encontrar_posicoes_g(self): #encontra todas as posições com G 
        posicoes = [] #lista de posições 
        for i, linha in enumerate(self._matriz): #percorre linhas 
            for j, char in enumerate(linha): #percorre colunas 
                if char == 'G' and not self.eh_parede(i, j): #se for G e n estiver em parede 
                    posicoes.append((i, j)) #adiciona a posição 
        return posicoes #retorna lista de posições dos fantasmas 

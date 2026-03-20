from inimigos.fantasma import Fantasma, ModoFantasma  #importa
import pygame  
from config import *

class Blinky(Fantasma): #classe que herda de fantasma
    def __init__(self, linha, coluna, tamanho_celula, pacman, mapa, tela): #init metodo construtpr que serve para cofigurar o fanntasma assim que ele é cirado 
        super().__init__(linha, coluna, tamanho_celula, pacman, mapa, tela) #construtor da classe mae,classe mae (fantasma)
        self._cor_base = VERMELHO 
        self._cor_atual = self._cor_base #ele muda para cor azul quando o pac man come a bolinha
        self._nome = "Blinky"
        self.definir_ponto_dispersao(0, len(mapa.matriz[0]) - 1) #canto superior direito quando ele fica azul,ponto mapa

    @property #ler valores privados
    def cor_base(self): #permite acessar como se fosse um atributo comum, mas com segurança
        return self._cor_base #atributo privado

    @property
    def cor_atual(self):
        return self._cor_atual

    @cor_atual.setter  #permite controlar ou validar a atribuição de um valor como se fosse um atributo normal
    def cor_atual(self, valor):
        self._cor_atual = valor

    @property
    def nome(self):
        return self._nome

    def comportamento_perseguicao(self): #Blinky persegue diretamente pacman
        return (self.pacman.linha, self.pacman.coluna)    #mostra aonde o pac man ta 

    def atualizar_modo(self, tempo_jogo): #Blinky fica mais agressivo conforme o jogo avança
        if tempo_jogo > 60:  #depois de 1 minuto
            self.modo = ModoFantasma.PERSEGUICAO #entrando no modo de perseguição
        elif tempo_jogo > 30: #sse ele estiver dispeso ele fica em perseguição
            if self.modo == ModoFantasma.DISPERSO: #O fantasma fica no canto superior direito da tela por um tempo antes de voltar a perseguir o pac man ele meio que recua por um tempo
                self.modo = ModoFantasma.PERSEGUICAO #o fantasma corre atras do pac man tentando pegá-lo
                self.tempo_modo = pygame.time.get_ticks() #é uma função que retorna o tempo total que o jogo esta rodando,desde que o momento em que o pygame.init foi chamado

    def resetar(self): #reseta para posição inicial quando o jogador perde uma vida
        posicoes_g = self.mapa.encontrar_posicoes_g() #procura no mapa todas as posições ontem tem a letra G
        if posicoes_g:
            self.linha, self.coluna = posicoes_g[0]  #primeira posição G posição inicial dos fantasmas
        self.modo = ModoFantasma.DISPERSO #volta ao modo disperso
        self.cor_atual = self.cor_base #volta a ficar com a cor vermelha
        self.esta_comestivel = False #deixa de ser comestível
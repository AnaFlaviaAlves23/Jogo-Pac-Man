import pygame
from estado_base import Estado
from config import *

class GameOver(Estado): #classe que herda da classe estado 
    def __init__(self, tela):
        super().__init__() #inicializa a classe base (estado)
        self._tela = tela #aramzena onde será desenhado o estado
        self._fonte_titulo = pygame.font.SysFont(None, 72) #fonte titulo
        self._fonte = pygame.font.SysFont(None, 32) # fonte texto infomativo
        self._imagem_fundo = pygame.image.load("imagens/gameover_fundo.png").convert()
        self._imagem_fundo = pygame.transform.scale(self._imagem_fundo, (LARGURA, ALTURA)) #colando o tamanho certo da imagem usando as dimesoes config.py

        self._finalizado = False #indica que o estado ja terminou
        self._proximo_estado = None 

    @property #retorna a tela usado no estado atual
    def tela(self):
        return self._tela

    @tela.setter #permite alterar a tela se necessario
    def tela(self, valor):
        self._tela = valor

    @property #retona se o estado foi finalizado
    def finalizado(self):
        return self._finalizado

    @finalizado.setter #permite definir e alterar o estado #gerenciadorEstados para trocarr estados
    def finalizado(self, valor):
        self._finalizado = valor
    #define e acessa o nome do proximo estado a ser carregado apos o Game Over
    @property
    def proximo_estado(self):
        return self._proximo_estado

    @proximo_estado.setter
    def proximo_estado(self, valor):
        self._proximo_estado = valor

    def entrar(self):
        self.finalizado = False #reinicia o estado como não finalizado
        self.proximo_estado = None #ainda n foi definido o proximo estado

    def processar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN: #se a tecla foi pressionada
                if evento.key == pygame.K_RETURN: #tecla enter
                    self.finalizado = True  #marca o estado como finalizado
                    self.proximo_estado = "MENU" #e define que o proximo estado será o Menu
                elif evento.key == pygame.K_ESCAPE: #tecla esc
                    self.finalizado = True #tbm finaliza o estado
                    self.proximo_estado = None  #sai do jogo
    #enter volta ao menu / esc sair do jogo
    def atualizar(self, delta_time=0):
        pass

    def desenhar(self, tela):
        tela.blit(self._imagem_fundo, (0, 0)) #desenha a iamgem no fundo da tela 
        instrucao = self._fonte.render("Pressione ENTER para voltar ao menu", True, AMARELO) #renderiza uma mensagem com a fonte menor dizendo como voltar ao menu,usando o Amarelo
        tela.blit(instrucao, (LARGURA//2 - instrucao.get_width()//2, ALTURA//1.5)) #desenha o texto posicionando ele certo 

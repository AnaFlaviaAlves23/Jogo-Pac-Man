import pygame
from estado_base import Estado
from config import *

class Victory(Estado):
    def __init__(self, tela):
        super().__init__()
        self._tela = tela
        self._fonte = pygame.font.SysFont(None, 28)
        self._imagem_fundo = pygame.image.load("imagens/vitoria_fundo.png").convert()
        self._imagem_fundo = pygame.transform.scale(self._imagem_fundo, (LARGURA, ALTURA))

    @property
    def tela(self):
        return self._tela

    @tela.setter
    def tela(self, valor):
        self._tela = valor

    @property
    def fonte(self):
        return self._fonte

    @property
    def imagem_fundo(self):
        return self._imagem_fundo

    def entrar(self):
        self.finalizado = False
        self.proximo_estado = None

    def processar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    self.finalizado = True
                    self.proximo_estado = "MENU"
                elif evento.key == pygame.K_ESCAPE:
                    self.finalizado = True
                    self.proximo_estado = None  #sai do jogo

    def atualizar(self, delta_time=0):
        pass

    def desenhar(self, tela):
        tela.blit(self.imagem_fundo, (0, 0))

        instrucao = self.fonte.render("Pressione ENTER para voltar ao menu", True, VERMELHO)

        tela.blit(instrucao, (LARGURA // 2 - instrucao.get_width() // 2, ALTURA // 2.6))

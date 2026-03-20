import pygame
from estado_base import Estado
from config import *
from sistema_salvamento import SistemaSalvamento

class Pontuacoes(Estado):
    def __init__(self, tela):
        super().__init__()
        self._tela = tela
        self._fonte_titulo = pygame.font.SysFont(None, 50)
        self._fonte_itens = pygame.font.SysFont(None, 36)
        self._ranking_tempos = SistemaSalvamento.carregar_pontuacoes()
        self._dados_jogo = SistemaSalvamento.carregar_dados_jogo()
        self._ranking_pontuacoes = SistemaSalvamento.carregar_ranking_pontuacoes()

    @property
    def tela(self):
        return self._tela

    @tela.setter
    def tela(self, valor):
        self._tela = valor

    @property
    def fonte_titulo(self):
        return self._fonte_titulo

    @property
    def fonte_itens(self):
        return self._fonte_itens

    @property
    def pontuacoes(self):
        return self._pontuacoes

    @pontuacoes.setter
    def pontuacoes(self, valor):
        self._pontuacoes = valor

    def atualizar(self, delta_time=0):
        pass

    def processar_eventos(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                    self.finalizado = True
                    self.proximo_estado = "MENU"

    def desenhar(self, tela):
        tela.fill(COR_FUNDO)
        
        # Título
        titulo = self.fonte_titulo.render("TOP 10 PONTUAÇÕES", True, COR_TEXTO_MENU)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 30))

        # Exibir ranking
        if not self._ranking_pontuacoes:
            texto = self.fonte_itens.render("Nenhuma pontuação registrada", True, COR_TEXTO_MENU)
            tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 100))
        else:
            for i, entrada in enumerate(self._ranking_pontuacoes):
                # Formata o tempo
                minutos, segundos = divmod(entrada['tempo_decorrido'], 60)
                tempo_formatado = f"{minutos:02d}:{segundos:02d}"
                
                # Texto da entrada
                texto = f"{i+1}. Pts: {entrada['pontuacao']} | Vidas: {entrada['vidas']} | Tempo: {tempo_formatado}"
                render = self.fonte_itens.render(texto, True, COR_TEXTO_MENU)
                tela.blit(render, (LARGURA//2 - render.get_width()//2, 100 + i * 35))

        # Instrução
        texto = self.fonte_itens.render("Pressione ENTER para voltar", True, COR_TEXTO_MENU)
        tela.blit(texto, (LARGURA//2 - texto.get_width()//2, ALTURA - 50))
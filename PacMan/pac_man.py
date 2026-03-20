import pygame
import os
import math
from enum import Enum, auto
from typing import Optional, List, Tuple
from config import *

class Direcao(Enum):
    DIREITA = auto()
    ESQUERDA = auto()
    CIMA = auto()
    BAIXO = auto()

DIRECOES_VETOR = {
    Direcao.DIREITA: (1, 0),
    Direcao.ESQUERDA: (-1, 0),
    Direcao.CIMA: (0, -1),
    Direcao.BAIXO: (0, 1)
}

class PacMan:
    def __init__(self, mapa, fantasmas: Optional[List] = None):
        try:
            self._mapa = mapa
            self._fantasmas = fantasmas or []
            self.resetar_posicao()

            self._raio = TAMANHO_CELULA // 2 - 2
            self._pontuacao = 0
            self._vidas = 3
            self._velocidade = VELOCIDADE_PACMAN
            self._tempo_acumulado = 0
            self._esta_morto = False
            self._tempo_morte = 0
            self._invencivel = False
            self._tempo_invencibilidade = 0
            self._posicao_morte = None

            self._som_power_pellet = self._carregar_som("power_pellet.wav", 0.02)
            self._som_bolinha = self._carregar_som("bolinha.wav", 0.02)
            self._som_morte = self._carregar_som("morte_pacman.wav", 0.1)

            self._frames = self._carregar_frames()
            self._anim_fps = 10
            self._anim_index = 0
            self._anim_timer = 0
        except Exception as e:
            print(f"Erro na inicialização do PacMan: {e}")

    @property
    def pontuacao(self):
        return self._pontuacao

    @pontuacao.setter
    def pontuacao(self, valor):
        self._pontuacao = max(0, valor)

    @property
    def vidas(self):
        return self._vidas

    @vidas.setter
    def vidas(self, valor):
        self._vidas = max(0, valor)

    @property
    def invencivel(self):
        return self._invencivel

    @invencivel.setter
    def invencivel(self, valor):
        self._invencivel = bool(valor)

    @property
    def esta_morto(self):
        return self._esta_morto

    @esta_morto.setter
    def esta_morto(self, valor):
        self._esta_morto = bool(valor)

    @property
    def frames(self):
        return self._frames

    @property
    def raio(self):
        return self._raio

    @property
    def mapa(self):
        return self._mapa

    @property
    def fantasmas(self):
        return self._fantasmas

    @fantasmas.setter
    def fantasmas(self, valor):
        self._fantasmas = valor or []

    # === Métodos auxiliares ===
    def _carregar_som(self, nome_arquivo: str, volume: float) -> Optional[pygame.mixer.Sound]:
        try:
            caminho = os.path.join("sons", nome_arquivo)
            if os.path.exists(caminho):
                som = pygame.mixer.Sound(caminho)
                som.set_volume(volume)
                return som
            print(f"Aviso: Som não encontrado: {nome_arquivo}")
        except Exception as e:
            print(f"Erro ao carregar som {nome_arquivo}: {e}")
        return None

    def _tocar_som(self, som: Optional[pygame.mixer.Sound]):
        try:
            if som and not self.esta_morto:
                som.play()
        except Exception as e:
            print(f"Erro ao tocar som: {e}")

    def _carregar_frames(self):#pam man andar
        try:
            frames = {d: [] for d in Direcao}
            for direcao in Direcao:
                for i in range(3):
                    frame = pygame.Surface((TAMANHO_CELULA, TAMANHO_CELULA), pygame.SRCALPHA)
                    pygame.draw.circle(frame, COR_PACMAN, (TAMANHO_CELULA // 2, TAMANHO_CELULA // 2), self.raio)
                    abertura = (i + 1) * 30
                    pontos = self._calcular_pontos_boca(direcao, abertura)
                    if pontos:
                        pygame.draw.polygon(frame, (0, 0, 0, 0), pontos)
                    frames[direcao].append(frame)
            return frames
        except Exception as e:
            print(f"Erro ao carregar frames: {e}")
            return {}

    def _calcular_pontos_boca(self, direcao: Direcao, abertura: float) -> Optional[List[Tuple[int, int]]]:
        try:
            centro = (TAMANHO_CELULA // 2, TAMANHO_CELULA // 2)
            raio = self.raio
            ang = math.radians(abertura)
            sin_ang = raio * math.sin(ang)
            if direcao == Direcao.DIREITA:
                return [centro, (centro[0] + raio, centro[1] - sin_ang), (centro[0] + raio, centro[1] + sin_ang)]
            elif direcao == Direcao.ESQUERDA:
                return [centro, (centro[0] - raio, centro[1] - sin_ang), (centro[0] - raio, centro[1] + sin_ang)]
            elif direcao == Direcao.CIMA:
                return [centro, (centro[0] - sin_ang, centro[1] - raio), (centro[0] + sin_ang, centro[1] - raio)]
            elif direcao == Direcao.BAIXO:
                return [centro, (centro[0] - sin_ang, centro[1] + raio), (centro[0] + sin_ang, centro[1] + raio)]
            return None
        except Exception as e:
            print(f"Erro ao calcular pontos da boca: {e}")
            return None

    def resetar_posicao(self):
        try:
            for i, linha in enumerate(self.mapa.matriz):
                for j, c in enumerate(linha):
                    if c == "P":
                        self.linha, self.coluna = i, j
                        self.direcao = (0, 0)
                        self.direcao_desejada = (0, 0)
                        self.direcao_visual = Direcao.DIREITA
                        self.ultima_direcao_valida = Direcao.DIREITA
                        self.esta_se_movendo = False
                        self._anim_index = 0
                        return
            raise ValueError("Pac-Man não tem posição inicial (símbolo 'P' no mapa).")
        except Exception as e:
            print(f"Erro ao resetar posição: {e}")

    def processar_eventos(self, eventos):#teclado
        try:
            for e in eventos:
                if e.type == pygame.KEYDOWN:
                    if e.key == pygame.K_UP:
                        self.direcao_desejada = DIRECOES_VETOR[Direcao.CIMA]
                        self.direcao_visual = Direcao.CIMA
                    elif e.key == pygame.K_DOWN:
                        self.direcao_desejada = DIRECOES_VETOR[Direcao.BAIXO]
                        self.direcao_visual = Direcao.BAIXO
                    elif e.key == pygame.K_LEFT:
                        self.direcao_desejada = DIRECOES_VETOR[Direcao.ESQUERDA]
                        self.direcao_visual = Direcao.ESQUERDA
                    elif e.key == pygame.K_RIGHT:
                        self.direcao_desejada = DIRECOES_VETOR[Direcao.DIREITA]
                        self.direcao_visual = Direcao.DIREITA
        except Exception as e:
            print(f"Erro ao processar eventos: {e}")

    def verificar_teletransporte(self):
        try:
            if self.coluna < 0:
                self.coluna = len(self.mapa.matriz[0]) - 1
            elif self.coluna >= len(self.mapa.matriz[0]):
                self.coluna = 0
        except Exception as e:
            print(f"Erro ao verificar teletransporte: {e}")

    def mover(self, delta_time: float):
        try:
            if self.esta_morto:
                return

            self._tempo_acumulado += delta_time
            movimento = self._velocidade * self._tempo_acumulado

            while movimento >= 1.0:
                self._tempo_acumulado -= 1.0 / self._velocidade
                movimento -= 1.0

                nova_linha = self.linha + self.direcao_desejada[1]
                nova_coluna = self.coluna + self.direcao_desejada[0]

                if not self.mapa.eh_parede(nova_linha, nova_coluna):
                    self.direcao = self.direcao_desejada
                    self.ultima_direcao_valida = self.direcao_visual
                else:
                    self.direcao = DIRECOES_VETOR[self.ultima_direcao_valida]
                    nova_linha = self.linha + self.direcao[1]
                    nova_coluna = self.coluna + self.direcao[0]

                    if self.mapa.eh_parede(nova_linha, nova_coluna):
                        self.esta_se_movendo = False
                        return

                self.linha += self.direcao[1]
                self.coluna += self.direcao[0]
                self.verificar_teletransporte()
                self.esta_se_movendo = True
        except Exception as e:
            print(f"Erro ao mover PacMan: {e}")

    def verificar_colisao_bolinhas(self):
        try:
            if (self.linha, self.coluna) in self.mapa.bolinhas:
                self.pontuacao += PONTOS_BOLINHA
                self._tocar_som(self._som_bolinha)
                self.mapa.bolinhas.remove((self.linha, self.coluna))
        except Exception as e:
            print(f"Erro na verificação de colisão com bolinhas: {e}")

    def verificar_colisao_power_pellets(self):
        try:
            if (self.linha, self.coluna) in self.mapa.power_pellets:
                self.pontuacao += PONTOS_POWER_PELLET
                self._tocar_som(self._som_power_pellet)
                self.mapa.power_pellets.remove((self.linha, self.coluna))
                self.invencivel = True
                self._tempo_invencibilidade = pygame.time.get_ticks()
                for fantasma in self.fantasmas:
                    fantasma.entrar_modo_assustado()
        except Exception as e:
            print(f"Erro na verificação de colisão com power pellets: {e}")

    def verificar_fim_invencibilidade(self):
        try:
            if self.invencivel:
                tempo_atual = pygame.time.get_ticks()
                if tempo_atual - self._tempo_invencibilidade > TEMPO_INVENCIBILIDADE:
                    self.invencivel = False
                    for fantasma in self.fantasmas:
                        fantasma.sair_modo_assustado()
        except Exception as e:
            print(f"Erro ao verificar fim da invencibilidade: {e}")

    def perder_vida(self):
        try:
            if not self.esta_morto:
                self.vidas -= 1
                self.esta_morto = True
                self._tempo_morte = pygame.time.get_ticks()
                self._posicao_morte = (self.linha, self.coluna)
                self._tocar_som(self._som_morte)
        except Exception as e:
            print(f"Erro ao perder vida: {e}")

    def atualizar(self, mapa, delta_time, fantasmas):#vivo ou morto
        try:
            if self.esta_morto:
                if pygame.time.get_ticks() - self._tempo_morte > TEMPO_MORTE:
                    self.esta_morto = False
                    if self.vidas > 0:
                        self.resetar_posicao()
                return

            self.verificar_fim_invencibilidade()

            if self.esta_se_movendo:
                self._anim_timer += delta_time
                if self._anim_timer >= 1 / self._anim_fps:
                    self._anim_timer = 0
                    self._anim_index = (self._anim_index + 1) % len(self.frames[self.direcao_visual])
            else:
                self._anim_index = 0

            self.mover(delta_time)
            self.verificar_colisao_bolinhas()
            self.verificar_colisao_power_pellets()
        except Exception as e:
            print(f"Erro ao atualizar PacMan: {e}")

    def desenhar(self, tela: pygame.Surface):
        try:
            x = self.coluna * TAMANHO_CELULA
            y = self.linha * TAMANHO_CELULA

            if self.esta_morto:
                cor = COR_INVENCIBILIDADE if (pygame.time.get_ticks() - self._tempo_morte) // 100 % 2 == 0 else COR_PACMAN
                pygame.draw.circle(tela, cor, (x + TAMANHO_CELULA // 2, y + TAMANHO_CELULA // 2), self.raio)
            else:
                frame = self.frames[self.direcao_visual][self._anim_index]
                tela.blit(frame, (x, y))
        except Exception as e:
            print(f"Erro ao desenhar PacMan: {e}")
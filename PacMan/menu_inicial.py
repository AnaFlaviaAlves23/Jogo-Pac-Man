import pygame
import os
from estado_base import Estado
from config import *
from sistema_salvamento import SistemaSalvamento #importa a classe que lida com salvar e carregar o jog  

class MenuInicial(Estado): #definir a classe que herda de Estado
    def __init__(self, tela): #init contrutor 
        super().__init__() #chama o contrutor Estado
        self._tela = tela #armazena a tela do jogo 
        self._selecionado = 0 #indice menu
        self._volume = 0.1 #volume inicial da musica de 0 a 1 
        self._fonte_itens = pygame.font.SysFont(None, 36) #fonte dos itens do menu
        self._fonte_volume = pygame.font.SysFont(None, 24) #fontes para o texto do volume 
        self._imagem_fundo = pygame.image.load("imagens/menu_fundo.png").convert() #carrega a imagem de fundo 
        self._imagem_fundo = pygame.transform.scale(self._imagem_fundo, (LARGURA, ALTURA)) #ajusta a imagem ao tamanho da tela 

        self._tem_save = SistemaSalvamento.carregar_jogo() is not None #verifica se há jogo salvo 
        self.atualizar_opcoes() #atualiza as opções do menu com base se tem save ou não 

    @property #retorna a tela atual usada para desenhar o menu
    def tela(self):
        return self._tela

    @tela.setter #define um nova tela para o menu
    def tela(self, valor):
        self._tela = valor

    @property  #retorna o indice da opcão do menu que esta atualmente selecionada 
    def selecionado(self):
        return self._selecionado

    @selecionado.setter #define qual item está selecionando no menu 
    def selecionado(self, valor):
        self._selecionado = valor

    @property #retorna o volume atual da musica de fundo 
    def volume(self):
        return self._volume

    @volume.setter
    def volume(self, valor):
        self._volume = max(0.0, min(1.0, valor)) #garante que o valor entre 0 e 1 
        pygame.mixer.music.set_volume(self._volume) #aplica esse volume ao mixer 

    @property #retorna a fonte usada para os textos das opções do menu 
    def fonte_itens(self):
        return self._fonte_itens

    @property #retorna a fonte usada para desenhar o texto do volume no canto da tela 
    def fonte_volume(self):
        return self._fonte_volume

    @property #retorna a imagem de fundo usada na tela do menu 
    def imagem_fundo(self):
        return self._imagem_fundo

    @property #retorna se existe o não um jogo salvo (True ou False )
    def tem_save(self):
        return self._tem_save

    @tem_save.setter
    def tem_save(self, valor):
        self._tem_save = valor #atualiza o valor interno 
        self.atualizar_opcoes() #atualiza o menu com ou sem "CONTINUAR "

    def atualizar_opcoes(self):
        self.opcoes = [      
            ("JOGAR", "JOGO"), #começa um novo jogo 
            ("CONTINUAR", "CONTINUAR" if self.tem_save else None), #so permite continuar se houver save
            ("PONTUAÇÕES", "PONTUACOES"), #vai para a tela de pontuação 
            ("SAIR", "SAIR"), #encerra o jogo
        ]

    def entrar(self):
        self.finalizado = False #marca que o menu ainda n terminou 
        self.proximo_estado = None
        self.tem_save = SistemaSalvamento.carregar_jogo() is not None
        self.atualizar_opcoes()

        try:
            pygame.mixer.music.load("sons/musica_menu.mp3")
            pygame.mixer.music.play(-1) #tocar em llop
            pygame.mixer.music.set_volume(self.volume) #ajustar esse volume
        except pygame.error as e:
            print(f"Erro ao carregar música: {e}")

    def processar_eventos(self, eventos):
        mouse_pos = pygame.mouse.get_pos()

        for i, (_, _) in enumerate(self.opcoes):
            item_rect = self._calcular_retangulo_item(i)
            if item_rect.collidepoint(mouse_pos):
                self.selecionado = i

        for evento in eventos: #pegar teclas
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                self._processar_clique()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    self._mover_selecao(-1)
                elif evento.key == pygame.K_DOWN:
                    self._mover_selecao(1)
                elif evento.key == pygame.K_RETURN:
                    self._processar_selecao()
                elif evento.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    self._ajustar_volume(pygame.K_RIGHT == evento.key)

    def _processar_selecao(self):
        escolha = self.opcoes[self.selecionado][1]

        if escolha:
            self.proximo_estado = escolha
            self.finalizado = True

    def sair(self):
        pygame.mixer.music.stop()

    def _calcular_retangulo_item(self, indice):
        y = ALTURA // 2.5 + indice * ESPACO_ITENS_MENU
        return pygame.Rect(LARGURA//2 - 100, y - 20, 200, 40)

    def _mover_selecao(self, direcao):
        self.selecionado = (self.selecionado + direcao) % len(self.opcoes)

    def _processar_clique(self):
        if self.selecionado != -1:
            if self.opcoes[self.selecionado][0] == "JOGAR":
                try:
                    if os.path.exists(ARQUIVO_SAVE):
                        os.remove(ARQUIVO_SAVE)
                except Exception as e:
                    print(f"Erro ao limpar save: {e}")
            self._processar_selecao()

    def _ajustar_volume(self, aumentar):
        nova_volume = self.volume + (0.1 if aumentar else -0.1)
        self.volume = nova_volume 
        
    def atualizar(self, delta_time):
        pass

    def desenhar(self, tela):
        tela.blit(self.imagem_fundo, (0, 0))

        for i, (texto, _) in enumerate(self.opcoes):
            cor = VERMELHO if self.selecionado == i else AMARELO
            y_pos = ALTURA // 2.5 + i * ESPACO_ITENS_MENU

            if self.selecionado == i:
                item_rect = self._calcular_retangulo_item(i)
                pygame.draw.rect(tela, (50, 50, 50),
                                 item_rect.inflate(10, 10),
                                 border_radius=5)

            self._renderizar_texto_centralizado(
                tela, texto, self.fonte_itens,
                y_pos, cor)

        volume_texto = f"Volume: {int(self.volume * 100)}%"
        self._renderizar_texto(
            tela, volume_texto, self.fonte_volume,
            LARGURA - 110, ALTURA - 20, AMARELO)

    def _renderizar_texto_centralizado(self, tela, texto, fonte, y, cor):
        texto_surf = fonte.render(texto, True, cor)
        texto_rect = texto_surf.get_rect(center=(LARGURA//2, y))
        tela.blit(texto_surf, texto_rect)

    def _renderizar_texto(self, tela, texto, fonte, x, y, cor):
        texto_surf = fonte.render(texto, True, cor)
        tela.blit(texto_surf, (x, y))

import pygame
import os #carregar aqruivos ,salvar
from estado_base import Estado #menujogo,game ver
from config import * #fps,cores,tamanho
from mapa import Mapa
from matriz import MAPA_MATRIZ #estrura do mapa 
from pac_man import PacMan
from sistema_salvamento import SistemaSalvamento #salvar e carregar o estado do jogo
from inimigos.fantasma import Fantasma, ModoFantasma #comportamento dos fantasmas 
from inimigos.blinky import *
from inimigos.clyde import *
from inimigos.pinky import *
from inimigos.inky import *

class JogoPrincipal(Estado): #classe que herda do estado que é um sistema de contro de estados como menu jogo,game over 
    def __init__(self, tela, continuar=False): #construtor que recebe a tela do pygame para continuar o jogo salvo ou iniciar um novo
        super().__init__() #inicializa a classe base estado 
        self._tela = tela #armazeba a tela do jogo
        self._continuar = continuar #indica se vai continuar jogo salvo
        self._clock = pygame.time.Clock() #controlar FPS
        self._fonte = pygame.font.SysFont(None, 24) #fonte usada nos textos do jogo

        self._mapa = None #mapa do jogo
        self._fantasmas = [] #lista de fantasmas
        self._pacman = None #objetos pac-man

        self._som_ambiente = pygame.mixer.Sound("sons/ambiente_mapa.wav") #carrega som ambiente
        self._som_ambiente.set_volume(0.03) #define o volume do som
        self._som_ambiente.play(loops=-1) #troca o som em loop infinito

        self._tempo_decorrido = 0  #tempo total acumulado do jogo
        self._tempo_inicio = 0    #tick de quando a partida começou 
        self._tempo_ultimo_salvamento = 0  #marca ultimo momento de salvamento
        self._tempo_sessao_atual = 0  #tempo da sessão atual do jogo

        self.inicializar_jogo(self._continuar) #inicializar o jogo(novo ou carregado)

    @property #permite acessar obj.tela em vez de obj.get_tela( )
    def tela(self):
        return self._tela

    @property  
    def continuar(self):
        return self._continuar #retorna se o jogo deve continuar rodando

    @continuar.setter #permite alterar o valor
    def continuar(self, valor):
        self._continuar = bool(valor) #valor convertido para booleando

    @property
    def clock(self): 
        return self._clock # retorna controla o FPS

    @property
    def fonte(self):
        return self._fonte #retorna a fonte usada para textos na tela

    @property
    def mapa(self):
        return self._mapa #retorna o labitinto,bolinhas especias,bolinhas normais

    @mapa.setter #permite atribuir um novo mapa no jogo
    def mapa(self, valor):
        self._mapa = valor

    @property #retorna o objeto Pac-Man
    def pacman(self):
        return self._pacman

    @pacman.setter
    def pacman(self, valor): #permite definir um novo objeto Pac man reiniciar o jogo
        self._pacman = valor

    @property #retorna todos os fantasmas
    def fantasmas(self):
        return self._fantasmas

    @fantasmas.setter
    def fantasmas(self, valor):
        self._fantasmas = valor #permite definir novos fantasmas

    @property
    def som_ambiente(self):
        return self._som_ambiente #retorna o som ambiente do jogo (loop de fundo )

    @property
    def tempo_decorrido(self):
        return self._tempo_decorrido #retorna o tempo toal que passou desde o inicio

    @tempo_decorrido.setter #permitir definir o tempo decorrido manualmente
    def tempo_decorrido(self, valor):
        self._tempo_decorrido = valor

    @property    #retorna o tempo que a fase atual começou
    def tempo_inicio(self):
        return self._tempo_inicio

    @tempo_inicio.setter #pemiir definir o tempo ao reinicar a fase
    def tempo_inicio(self, valor):
        self._tempo_inicio = valor
 
    @property   #retorna o ultimo salvamento da partida
    def tempo_ultimo_salvamento(self):
        return self._tempo_ultimo_salvamento

    @tempo_ultimo_salvamento.setter #permite definir esse tempo (util para ao save)
    def tempo_ultimo_salvamento(self, valor):
        self._tempo_ultimo_salvamento = valor

    @property  #retorna o tempo da sessão atual do jogo 
    def tempo_sessao_atual(self):
        return self._tempo_sessao_atual

    @tempo_sessao_atual.setter #define o método setter para a propiedade tempo_sessão_atual
    def tempo_sessao_atual(self, valor): 
        self._tempo_sessao_atual = valor #é o valor passado a variaves privada

    def inicializar_jogo(self, continuar):
        try:
            if not continuar and os.path.exists(ARQUIVO_SAVE):
                os.remove(ARQUIVO_SAVE) #apaga arquivo salvo anterior se for novo jogo

            if continuar:
                dados = SistemaSalvamento.carregar_jogo() #tenta carregar dados salvos
                if dados:
                    self._carregar_estado(dados) #se existir save, carrega
                    return
                else:
                    print("Nenhum dado salvo encontrado. Iniciando novo jogo...")

            self._novo_jogo() #caso não haja save ou o jogo seja novo, inicia um novo
        except Exception as e:
            print(f"Erro ao inicializar o jogo: {e}")

    def _carregar_estado(self, dados): #carrega o jogo a partir de um dicionario dados
        try:
            self.mapa = Mapa(dados['mapa']) #cria o mapa com a matriz salva
            self.mapa.bolinhas = set(tuple(pos) for pos in dados['bolinhas']) #restaura as bolinhas 
            self.mapa.power_pellets = set(tuple(pos) for pos in dados['power_pellets']) #restaura as bolinhas magicas

            self.pacman = PacMan(self.mapa) #cria um novo pac man com base no mapa 
            self.pacman.pontuacao = dados['pontuacao'] #restaura pontuação 
            self.pacman.vidas = dados['vidas'] #restaura vidas restantes 

            self._inicializar_fantasmas() #incializa os fantasmas

            self.pacman.fantasmas = self.fantasmas #liga os fanstasmas ao pac-man
            for fantasma in self.fantasmas:
                fantasma.pacman = self.pacman #liga o pac man aos fantasmas

            self.tempo_decorrido = dados.get('tempo_decorrido', 0) #recupera o tempo ja jogado
        except Exception as e:
            print(f"Erro ao carregar estado: {e}")

    def _novo_jogo(self):
        try: #tentar executar o bloco abaixo
            self.mapa = Mapa(MAPA_MATRIZ) #cria uma nota isntazia do mapa a partir da matriz
            self.pacman = PacMan(self.mapa) #cria o pac man informando onde ele vai se mover 
            self.pacman.pontuacao = 0 #zera a pontuação ao reiniciar o jogo
            self.pacman.vidas = 3 #defina as vidas do pac man
            self.tempo_decorrido = 0 #relogio do jogo reinicia 
            self._inicializar_fantasmas() #coloca eles no mapa e define seus estados
        except Exception as e:
            print(f"Erro ao iniciar novo jogo: {e}") #exibi uma mensagem de erro

    def _inicializar_fantasmas(self):# encontra as posições dos G no mapa e cria os 4 
        try:
            posicoes_g = self.mapa.encontrar_posicoes_g() #encontra os G
            if len(posicoes_g) < 4:
                raise ValueError("Erro: mapa precisa conter pelo menos 4 posições 'G' para os fantasmas.")

            posicoes_g.sort(key=lambda pos: (pos[0], pos[1])) #ordenada as posições para mandar consistencia

            self.fantasmas = [
                Blinky(posicoes_g[0][0], posicoes_g[0][1], TAMANHO_CELULA, self.pacman, self.mapa, self.tela), #cria cada fantasma em uma posição G,passando o Pac-man e o mapa como referencias
                Pinky(posicoes_g[1][0], posicoes_g[1][1], TAMANHO_CELULA, self.pacman, self.mapa, self.tela),
                Inky(posicoes_g[2][0], posicoes_g[2][1], TAMANHO_CELULA, self.pacman, self.mapa, self.tela),
                Clyde(posicoes_g[3][0], posicoes_g[3][1], TAMANHO_CELULA, self.pacman, self.mapa, self.tela)
            ]
            #velocidade de cada fantasma 
            self.fantasmas[0].velocidade = 90
            self.fantasmas[1].velocidade = 70
            self.fantasmas[2].velocidade = 70
            self.fantasmas[3].velocidade = 40

            self.pacman.fantasmas = self.fantasmas #conecta os fantasmas ao pac man

        except Exception as e:
            print(f"Erro ao inicializar fantasmas: {e}")


    def _calcular_tempo_total(self):
        try:
            self.tempo_sessao_atual = (pygame.time.get_ticks() - self.tempo_inicio) // 1000 #calcula o tempo da sessão atual em segudnos 
            return self.tempo_decorrido + self.tempo_sessao_atual #retorna o tempo total do jogo 
        except Exception as e:
            print(f"Erro ao calcular tempo total: {e}") #caso tenho erro retorna o tempo da outra partida
            return self.tempo_decorrido

    def entrar(self): #reinicia o ambiente e marca tempo inicial
        try:
            self.finalizado = False #marca que o estado  do jogo não esta finalizado 
            self.proximo_estado = None #nao ha proximo estado defino ainda 
            self.tempo_inicio = pygame.time.get_ticks() #marca o tick atual como inicio da sessão 
            self.tempo_ultimo_salvamento = self.tempo_inicio #marca o ultimoo salvamento como agora
            self.som_ambiente.stop() #som ambeinte
            self.som_ambiente.play(-1) #som ambiente em loop infinito
        except Exception as e:
            print(f"Erro no método entrar: {e}")

    def sair(self): #para o menu e sair do jogo
        try:
            self.som_ambiente.stop() #para o som ambeinte
            self._salvar_estado() #salva o estado atual do jogo
        except Exception as e:
            print(f"Erro no método sair: {e}")

    def _salvar_estado(self): # salva o jogo atual no sistema de salvamento
        try:
            tempo_total = self._calcular_tempo_total() #calcula o tempo atual 
            SistemaSalvamento.salvar_jogo(self.pacman, self.mapa, tempo_total) #salva dados importantes 
            self.tempo_decorrido = tempo_total #atualiza o tempo decorrido acumulado 
            self.tempo_inicio = pygame.time.get_ticks() #reinica o contador de tempo para a proxima sessão 
        except Exception as e:
            print(f"Erro ao salvar estado: {e}")

    def processar_eventos(self, eventos): #verifica se a tecla ESC foi apertada e repassa os eventos ao pac-man
        try:
            for evento in eventos: #intera sobre cada evento 
                if evento.type == pygame.KEYDOWN: #se a tecla foi pressionada 
                    if evento.key == pygame.K_ESCAPE: #se a tecla esc foi pressioanda
                        self.finalizado = True #marca que o jogo deve finalizar essa fase
                        self.proximo_estado = "MENU" #define o proximo estado para o menu principal 
            self.pacman.processar_eventos(eventos) #repasse os evesntos para o objeto Pac -Man tratar
        except Exception as e:
            print(f"Erro ao processar eventos: {e}")

    def atualizar(self, delta_time=0): #atualiza tudo no jogo, tempo,colisões,vitorias
        try:
            if delta_time == 0: #se não foi informado
                delta_time = self.clock.tick(FPS) / 1000.0 #calcula com base NO FPS (em segundos )

            agora = pygame.time.get_ticks() #pega o tick atual do pygame 
            if agora - self.tempo_ultimo_salvamento >= 1000: #se passou pelo menso um segundo desde o ultimo salvamento , salva o estado
                self._salvar_estado() #salva o jogo 
                self.tempo_ultimo_salvamento = agora #atualiza o tempo do ultimo salvamento 

            self.pacman.atualizar(self.mapa, delta_time, self.fantasmas) #atualiza posição do pac-man 

            for fantasma in self.fantasmas: #atualiza cada fantasma 
                fantasma.atualizar(delta_time)

                if (fantasma.linha == self.pacman.linha and fantasma.coluna == self.pacman.coluna):#verifica colisão 
                    self._processar_colisao(fantasma) #trata colisão entre pac-man e fantasma 
            #se pac man ficou sem vida 
            if self.pacman.vidas <= 0:
                self.finalizado = True #marca que o jogo terminou 
                tempo_total = self._calcular_tempo_total() #calcula o tempo total 
                SistemaSalvamento.salvar_pontuacao( #salva  pontuação ,vida  e tempo no sistema de salvamento
                    pontuacao=self.pacman.pontuacao,
                    vidas=self.pacman.vidas,
                    tempo_decorrido=tempo_total
                )
                self.proximo_estado = "GAME_OVER" #defina o proximo estado para tela game over
 
            elif len(self.mapa.bolinhas) == 0 and len(self.mapa.power_pellets) == 0:             #se todas as blinhas e bolinhas especias foram coletar jgo vencido
                self.finalizado = True #marca vitoria
                self.proximo_estado = "VICTORY" #tela vitoria 
                tempo_total = self._calcular_tempo_total() #calcula tempo total 
                SistemaSalvamento.salvar_tempo_vitoria("Tempo", tempo_total) #salva tempo da vitoria 
        except Exception as e:
            print(f"Erro ao atualizar jogo: {e}")

    def _processar_colisao(self, fantasma): #recebe p fantasma que esbarrou no pac man 
        try:
            if fantasma.modo == ModoFantasma.ASSUSTADO: #se o fantasma estiver assustando pode ser comido 
                self.pacman.pontuacao += PONTOS_COMER_FANTASMA #pontos por comer 
                fantasma.ser_comido() #o fantasma que foi comido volta para casa 
            elif fantasma.modo == ModoFantasma.CASA: #se o fanstasms esta na casa ignora colisçao 
                pass
            elif not self.pacman.invencivel: #se o fantasma assustado n esta em casa o pac man é invencivel 
                self.pacman.perder_vida() #pac man perde uma vida
                if self.pacman.vidas > 0: #se pac man tem mais vida 
                    self._resetar_posicoes() #reseta posições de pac man e fantasmas 
        except Exception as e:
            print(f"Erro ao processar colisão: {e}")

    def _resetar_posicoes(self): #coloca personagens nas posições iniciais 
        try:
            self.pacman.resetar_posicao() #reseta posição do pac-man
            for fantasma in self.fantasmas: #para cada fantasma 
                fantasma.resetar() #reseta sua posição 
        except Exception as e:
            print(f"Erro ao resetar posições: {e}")

    def desenhar(self, tela): #desenha tudo na tela,mapa,pac-man,fantasmas,vidas,tempo
        try:
            tela.fill(COR_FUNDO) #preto
            self.mapa.desenhar(tela) #desenha o mapa na tela 
            self.pacman.desenhar(tela) #desenha o pac man 

            for fantasma in self.fantasmas: #desenha cada fantasma 
                fantasma.desenhar()

            tempo_total = self._calcular_tempo_total() #calcula o tempo toal jogado 
            minutos, segundos = divmod(tempo_total, 60) #converte segundo para minutos 

            textos = [
                f"Pontos: {self.pacman.pontuacao}", #texto pontuação 
                f"Vidas: {self.pacman.vidas}", #texto de vidas 
                f"Tempo: {minutos:02d}:{segundos:02d}" #texto formato MM:SS
            ]

            for i, texto in enumerate(textos): #para cada texto renderixa e posiciona na tela 
                texto_render = self.fonte.render(texto, True, AMARELO) #renderiza amarelo 
                pos_x = [10, LARGURA - 100, LARGURA // 2 - 50][i] #posição horizontal texto (esquerda,direita,centro )
                tela.blit(texto_render, (pos_x, 2)) #desenha o texto na tela na posição calculada
        except Exception as e:
            print(f"Erro ao desenhar jogo: {e}")

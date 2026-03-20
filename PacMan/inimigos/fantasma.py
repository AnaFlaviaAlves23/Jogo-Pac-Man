import pygame  #usando para gráficos, som e interação do jogo
import math #funções matematica como raiz 
from enum import Enum, auto #definir modos dos fantasmas com valores automaticos
from config import * #cores,constantes,fontes

class ModoFantasma(Enum): #funcao do enum que coloca os valores automaticamente
    DISPERSO = auto()  #vai para o canto do mapa
    PERSEGUICAO = auto() #persegue o pac-man
    ASSUSTADO = auto() 
    CASA = auto() #fantasmas comido volta para casa
    SAINDO_CASA = auto()  #momento que os fantasmas sai da casa

class Fantasma:
    def __init__(self, linha, coluna, tamanho_celula, pacman, mapa, tela): #recebe a posição inicial,tamanho celula, referencia ao Pac-Man,mapa e tela
        self._linha = linha #guarda posição linha 
        self._coluna = coluna #guarda posicao coluna
        self._tamanho_celula = tamanho_celula #define o tamanho grafico da celula
        self._pacman = pacman #acessar o pac man
        self._mapa = mapa #acassar o mapa
        self._tela = tela #tela onnde será desenhado

        self._posicao_pixel = pygame.Vector2(coluna * tamanho_celula, linha * tamanho_celula) #calcula em pixels a posicao do fantasma

        self._velocidade_padrao = 100  #velocidade do fantasma
        self._velocidade = self._velocidade_padrao

        self._cor_base = (255, 0, 0) #vermelho
        self._cor_atual = self._cor_base #muda quando ele fica azul
        self._raio = tamanho_celula // 2 - 2 #desenha o corpo
        self._nome = "Fantasma" #é substituido em herança cada nome do fasntasma

        self._direcao = (0, 0) #direcao atual do movimento
        self._direcao_desejada = (0, 0) #para aonde ele quer ir avaliando cade celula

        self._modo = ModoFantasma.DISPERSO   #Começa no disperso
        self._tempo_modo = 0 #estado atual 
        self._tempo_assustado = 0
        self._esta_comestivel = False  #o pac man pode comer
        self._voltando_para_casa = False #fanstasma foi comido

        self._ponto_dispersao = (0, 0) #guardar o canto do mapa aonde o fantasma vai quando ele fica no modo disperso

        self._anim_index = 0 #indice da imagem
        self._anim_timer = 0 #contador de tempo
        self._anim_fps = 8 #a iamgem do fantasma muda 8 vezes por segundo para dar a sensação de movimento

# todos os property serve para acasse ou modicar atributos provados de forma segura

    @property  #retorna
    def linha(self):
        return self._linha

    @linha.setter  #permite
    def linha(self, valor):
        self._linha = valor

    @property  #retorna
    def coluna(self):
        return self._coluna

    @coluna.setter  #permite
    def coluna(self, valor):
        self._coluna = valor

    @property  #retorna
    def tamanho_celula(self):
        return self._tamanho_celula

    @tamanho_celula.setter  #permite 
    def tamanho_celula(self, valor):
        self._tamanho_celula = valor

    @property  #retorna 
    def pacman(self):
        return self._pacman

    @pacman.setter  #permite 
    def pacman(self, valor):
        self._pacman = valor

    @property #retorna 
    def mapa(self):
        return self._mapa

    @mapa.setter #permite
    def mapa(self, valor):
        self._mapa = valor

    @property #retorna 
    def tela(self):
        return self._tela

    @tela.setter #permite
    def tela(self, valor):
        self._tela = valor

    @property #retorna 
    def posicao_pixel(self):
        return self._posicao_pixel

    @posicao_pixel.setter #permite 
    def posicao_pixel(self, valor):
        self._posicao_pixel = valor

    @property #retorna 
    def velocidade(self):
        return self._velocidade

    @velocidade.setter #permite 
    def velocidade(self, valor):
        self._velocidade = valor

    @property #retorna 
    def cor_base(self):
        return self._cor_base

    @cor_base.setter #permite
    def cor_base(self, valor):
        self._cor_base = valor

    @property #retorna
    def cor_atual(self):
        return self._cor_atual

    @cor_atual.setter #permite 
    def cor_atual(self, valor):
        self._cor_atual = valor

    @property #retorna 
    def raio(self):
        return self._raio

    @raio.setter #permite 
    def raio(self, valor):
        self._raio = valor

    @property #retorna 
    def nome(self):
        return self._nome

    @nome.setter #permite 
    def nome(self, valor):
        self._nome = valor

    @property #retorna 
    def direcao(self):
        return self._direcao

    @direcao.setter #permite
    def direcao(self, valor):
        self._direcao = valor

    @property #retorna 
    def direcao_desejada(self):
        return self._direcao_desejada

    @direcao_desejada.setter #permite 
    def direcao_desejada(self, valor):
        self._direcao_desejada = valor

    @property #retorna
    def modo(self):
        return self._modo

    @modo.setter #permite
    def modo(self, valor):
        self._modo = valor

    @property #retorna
    def tempo_assustado(self):
        return self._tempo_assustado

    @tempo_assustado.setter #permite 
    def tempo_assustado(self, valor):
        self._tempo_assustado = valor

    @property #retorna 
    def esta_comestivel(self):
        return self._esta_comestivel

    @esta_comestivel.setter #permite
    def esta_comestivel(self, valor):
        self._esta_comestivel = valor

    @property #retorna
    def voltando_para_casa(self):
        return self._voltando_para_casa

    @voltando_para_casa.setter #permite
    def voltando_para_casa(self, valor):
        self._voltando_para_casa = valor

    @property #retorna
    def ponto_dispersao(self):
        return self._ponto_dispersao

    @ponto_dispersao.setter #permite modificar
    def ponto_dispersao(self, valor):
        self._ponto_dispersao = valor

    def definir_ponto_dispersao(self, linha, coluna): #define onde o fantasma de move DISPERSO , 4 cantos da tela
        self._ponto_dispersao = (linha, coluna) #guarda a coordenada (linha,coluna) o fantasma usará como alvo nesse modo

    def entrar_modo_assustado(self): #metodo  quando o pac man come a bolinha especial
        try:
            if self._modo not in (ModoFantasma.CASA, ModoFantasma.SAINDO_CASA): #so estra nesse modo se o fantasma n tiver no G
                self._modo = ModoFantasma.ASSUSTADO #muda para ASSUTADO azul
                self._tempo_assustado = pygame.time.get_ticks() #salva tempo atual calcula quando ele deve voltar ao normal
                self._cor_atual = COR_FANTASMA_ASSUSTADO #fica azul
                self._esta_comestivel = True #pac - man pode comer ele 
                self._velocidade = max(50, self._velocidade_padrao - 40) #velocidade reduzida,nunca menor que 50
        except Exception as e:
            print(f"Erro ao entrar no modo assustado: {e}")

    def sair_modo_assustado(self): #metodo finaliza o ASSUTADO e retorna para o modo padrão, cor e velocidade padrao
        try:
            if self._modo == ModoFantasma.ASSUSTADO:  #verifica se o fantasma esta no modo assuntado
                self._modo = ModoFantasma.PERSEGUICAO #volta para o modo perseguição
                self._cor_atual = self._cor_base ##restaudra a cor original
                self._esta_comestivel = False #nao esta comestivel
                self._velocidade = self._velocidade_padrao #velocidade normal
        except Exception as e:
            print(f"Erro ao sair do modo assustado: {e}") #concerta qual quer erro

    def verificar_fim_assustado(self): #metodo que verifica se o tempo do modo assustado acabaou
        try:
            if self._modo == ModoFantasma.ASSUSTADO: #ve se ele ainda ta assuntado
                if pygame.time.get_ticks() - self._tempo_assustado > TEMPO_ASSUSTADO: #ve se o tempo ja passou
                    self.sair_modo_assustado() #sai ASSUSTADO
        except Exception as e:
            print(f"Erro ao verificar fim do modo assustado: {e}") #concerta qual quer erro

    def ser_comido(self): #metodo que trata quando ele é comido pelo Pac-Man
        try:
            if self._modo == ModoFantasma.ASSUSTADO: #so e comido quando ASSUSTAOD
                self._modo = ModoFantasma.CASA #volta para G
                self._cor_atual = self._cor_base #volta a cor normal
                self._esta_comestivel = False #não pode mais ser comido
                self._voltando_para_casa = True #marca que esta retornando ao ponto G
                self._velocidade = self._velocidade_padrao * 1.5 #acelera para voltar
                alvo = self._mapa.posicao_porta_casa #defina o alvo como porta da casa
                self._direcao = self.calcular_direcao_para_alvo(*alvo) #calcula a direção até a casa
                self._direcao_desejada = self._direcao #defina a direção desejada
        except Exception as e:
            print(f"Erro ao processar fantasma comido: {e}") #concerta qual quer erro

    def resetar(self): #metodo chamado quando o jogo reinicia ou o fantasma volta ao G
        try:
            self._linha, self._coluna = self._mapa.posicao_casa_fantasmas #posicao inicial G
            self._posicao_pixel = pygame.Vector2(self._coluna * self._tamanho_celula,
                                                 self._linha * self._tamanho_celula) #calcula a posição em pixels
            self._modo = ModoFantasma.SAINDO_CASA #começa saindo de cada
            self._tempo_assustado = pygame.time.get_ticks() #regista o tempo atual
            self._voltando_para_casa = False #ainda n esta voltando para a casa 
            self._esta_comestivel = False #nao esta comestivel
            self._cor_atual = self._cor_base #cor normal
            self._velocidade = self._velocidade_padrao #velocidade normal
            self._direcao = (0, -1) #começa se movendo para cima
        except Exception as e:
            print(f"Erro ao resetar fantasma: {e}") # converta qual quer erro

    def calcular_direcao_para_alvo(self, alvo_linha, alvo_coluna): #metodo para calcular direção distancia
        try:
            direcoes = [(0, -1), (0, 1), (-1, 0), (1, 0)] #esquerda,direita,cima,baixo
            direcoes_validas = [] #guardar as direções e suas distancias ao alvo

            for dx, dy in direcoes:
                if (dx, dy) == (-self._direcao[0], -self._direcao[1]): #ignora á direção atual para evitar volta
                    continue
                #calcula nova linha se o fantasma andar nesse direção
                nova_linha = self._linha + dy
                nova_coluna = self._coluna + dx

                if not self._mapa.eh_parede(nova_linha, nova_coluna): #verifica se a nova posição não pe pararede
                    distancia = math.hypot(nova_linha - alvo_linha, nova_coluna - alvo_coluna) #calcula a distancia da nova posição ate o alvo 
                    direcoes_validas.append(((dx, dy), distancia)) #adicona a direçao e distancia a lista de válidas

            if not direcoes_validas: #se n houver direções válidas, não se move
                return (0, 0)

            direcoes_validas.sort(key=lambda x: x[1]) #ordenda as direções válidas pela menor distancia até o alvo
            return direcoes_validas[0][0] #retorna a direção que leva mais perto do alvo
        except Exception as e:
            print(f"Erro ao calcular direção para alvo: {e}")
            return (0, 0) #erro para o fantasma 

    def determinar_alvo(self): #metodo para qual será o proximo alvo do fantasma com base no modo atual
        try:
            if self._voltando_para_casa: #fantasma voltando para casa dps de ser comigo
                return self._mapa.posicao_porta_casa #o alvo é a porta da casa dos fantasmas 
            elif self._modo == ModoFantasma.ASSUSTADO: #se estiver no modo assustado 
                dx = self._linha - self._pacman.linha #calcula a diferença da linha entre fantasma e pac-man
                dy = self._coluna - self._pacman.coluna #calcula a difereça da coluna 
                return (self._linha + dx * 2, self._coluna + dy * 2) #defina alvo como posição oposta ao Pac-Man
            elif self._modo == ModoFantasma.DISPERSO: #modo disperso
                return self._ponto_dispersao #vai canto especifico do mapa
            elif self._modo == ModoFantasma.PERSEGUICAO: #modo disperesão 
                return self.comportamento_perseguicao() #logica de perseguição definida para esse fantasma
            elif self._modo == ModoFantasma.SAINDO_CASA: #se estiver saido da casa
                return (self._linha, self._coluna - 1) #move-se uma celula para a esquerda para sair 
            return (self._linha, self._coluna) #caso nenhuma acima acontença, matém a posição atual como alvo  
        except Exception as e:
            print(f"Erro ao determinar alvo: {e}")
            return (self._linha, self._coluna) #caso de erro mantém o fanstama parado

    def comportamento_perseguicao(self): #metodo de comportamento perseguição #blink
        try:
            return (self._pacman.linha, self._pacman.coluna) #retorna a posição atual do Pac-Man
        except Exception as e:
            print(f"Erro no comportamento de perseguição: {e}")
            return (self._linha, self._coluna) #em caso de erro retorna a posição atual do fanstasma

    def atualizar(self, delta_time): #metodo atualizar
        try: 
            self.verificar_fim_assustado() #verifica se o tempo do metodo assuntado foi esgato e muda se ja for

            centro_celula = (int(self._posicao_pixel.x) % self._tamanho_celula == 0 and
                             int(self._posicao_pixel.y) % self._tamanho_celula == 0) #ele so toma decisão se etivier centralizado no labirinto

            if centro_celula or self._voltando_para_casa:
                self._linha = int(self._posicao_pixel.y // self._tamanho_celula)
                self._coluna = int(self._posicao_pixel.x // self._tamanho_celula) #atualiza a posição dos fantasmas com base pixel linha e coluna estejam sicronizados

                if self._voltando_para_casa and (self._linha, self._coluna) == self._mapa.posicao_casa_fantasmas:
                    self._voltando_para_casa = False
                    self._modo = ModoFantasma.SAINDO_CASA
                    self._tempo_assustado = pygame.time.get_ticks()
                    return #se ele foi comido e chegou na posilçao da casa ele volta para o modo sair da casa e reinicia o tempo

                if self._modo == ModoFantasma.SAINDO_CASA and pygame.time.get_ticks() - self._tempo_assustado > 2000: #dps de sair de casa ele muda de modo
                    self._modo = ModoFantasma.DISPERSO

                alvo = self.determinar_alvo()
                self._direcao_desejada = self.calcular_direcao_para_alvo(*alvo) #escolha um alvo com base no modo atual e calcula qual direção o leva mais proximo

                nova_linha = self._linha + self._direcao_desejada[1] #calcula a posição futura caso o fantasma se mova na direção desejada
                nova_coluna = self._coluna + self._direcao_desejada[0]
                if not self._mapa.eh_parede(nova_linha, nova_coluna): #ve se a celula para aonde ele quer ir n é uma parede
                    self._direcao = self._direcao_desejada #atualiza a direção atual do fanstasma para a desejada 
                elif self._voltando_para_casa: #recalcula uma nova direção para voltat para casa
                    self._direcao = self.calcular_direcao_para_alvo(*alvo) #evita que ele fica preso na parede ou canto
            #calcula a proxima celula para aonde esta esta se movendo com base na direção atual
            next_col = self._coluna + self._direcao[0]
            next_row = self._linha + self._direcao[1]

            if not self._mapa.eh_parede(next_row, next_col): #ve se a celula n é parede
                self._posicao_pixel.x += self._direcao[0] * self._velocidade * delta_time #tempo entre frames para garantir movimentos suaves
                self._posicao_pixel.y += self._direcao[1] * self._velocidade * delta_time #velocidade tempo* direção
            else:
                self._posicao_pixel.x = self._coluna * self._tamanho_celula  #centraliza o sprite na célula atual se acontecer dele encontrar parede
                self._posicao_pixel.y = self._linha * self._tamanho_celula  
                self._direcao = (0, 0) #para de se mover

            self._linha = int(self._posicao_pixel.y // self._tamanho_celula) #converta a posição em pixels para a posição linha /coluna na matriz do mapa
            self._coluna = int(self._posicao_pixel.x // self._tamanho_celula)

            largura = len(self._mapa.matriz[0]) * self._tamanho_celula #colunas mapa * tamanho de celula em pixels = largura totoal do mapa em pixls
            if self._posicao_pixel.x < 0: #ve se o fantasma caiu a posição pela esquerda da tela negativo
                self._posicao_pixel.x = largura - self._tamanho_celula #se ele caiu ele se teletransporta 
            elif self._posicao_pixel.x >= largura: #ve se deu certo dele se teletrasportar
                self._posicao_pixel.x = 0 #se tiver dado certo ele teletrasporta para a coluna mais a esquerda

            self._anim_timer += delta_time  #temporizador da animação com o tempo que passou 
            if self._anim_timer >= 1 / self._anim_fps: #verifica se o tempo acumulado atingiu o intervalo entre quadros da animação
                self._anim_timer = 0 #reinicia o temporizador da animação
                self._anim_index = (self._anim_index + 1) % 2 #indices de sprites da animação (piscar,mudar expressão)
        except Exception as e:
            print(f"Erro ao atualizar fantasma: {e}") #se alguma função atualizar de erro evite que o jogo trave

    def desenhar(self): #metodo desenhar da função
        try:
            x = int(self._posicao_pixel.x) #cordenadas aonde o fantasma será desenhado
            y = int(self._posicao_pixel.y)
            tamanho = self._tamanho_celula #armazena largura e altura do fanstasma
            cor = self._cor_atual #cores do fanstasma atual ou azul
            tela = self._tela #referencia aonde tudo sera desenhado

            #corpo arredondado (círculo superior + retângulo)
            pygame.draw.circle(tela, cor, (x + tamanho // 2, y + tamanho // 2), tamanho // 2) #parte de cima
            pygame.draw.rect(tela, cor, (x, y + tamanho // 2, tamanho, tamanho // 2)) #parte de baixo

            #saia do fantasma (ondinhas)
            ondas = 10 #numero dentro da saia
            largura_onda = tamanho // ondas #onde cada onda pode distribuir igualmente
            pontos = [] #polignos da saia
            for i in range(ondas + 1):
                px = x + i * largura_onda #posição x do ponto
                py = y + tamanho if i % 2 == 0 else y + tamanho - tamanho // 6 #zigue-zague
                pontos.append((px, py))
            pontos.append((x + tamanho, y + tamanho)) #fecha o poligno ligando as pontas
            pontos.append((x, y + tamanho))
            pygame.draw.polygon(tela, cor, pontos) #desenha a saia em zigue zag usando pontos definidos

            #olhos
            olho_raio = tamanho // 6 #define raio dos olhos
            olho_y = y + tamanho // 3 #altura dos olhos no corpo do fantasma
            olho_x1 = x + tamanho // 3 #define as posções dos dois olhos 
            olho_x2 = x + 2 * tamanho // 3

            pygame.draw.circle(tela, BRANCO, (olho_x1, olho_y), olho_raio) #desenhe os olhos brancos dos fantasmas
            pygame.draw.circle(tela, BRANCO, (olho_x2, olho_y), olho_raio)

            #pupilas
            pygame.draw.circle(tela, (0, 0, 255), (olho_x1, olho_y), olho_raio // 2) #desenhe as pupilas menores e centralizadas nos olhos
            pygame.draw.circle(tela, (0, 0, 255), (olho_x2, olho_y), olho_raio // 2)

            #boca se estiver assustado
            if self._modo == ModoFantasma.ASSUSTADO: #ve se ele está assustado
                boca_rect = pygame.Rect(x + tamanho // 3, y + tamanho // 2, tamanho // 3, tamanho // 6) #retangulo que serve para desenhar o arco da boca
                pygame.draw.arc(tela, (0, 0, 0), boca_rect, math.pi, 2 * math.pi, 2) #boca em formato de arvo virado para baixo ASSUTADO

        except Exception as e:
            print(f"Erro ao desenhar fantasma: {e}") #captura e imprime qual quer erro que ocorra no processo de desenho

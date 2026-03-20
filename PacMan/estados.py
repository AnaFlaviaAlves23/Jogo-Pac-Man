import pygame

class GerenciadorEstados: #classe para gerenciar menu,jogando,game over
    def __init__(self, estados, estado_inicial, tela):
        self._estados = estados #todos estados possivies do jogo
        self._tela = tela #tela onde os estados serão desenhados
        self._estado_atual = None #inicializa o estado menu como None
        self.estado_atual = estado_inicial  #usa o setter para inicializar

    @property
    def estados(self): #retorna os estados possiveis
        return self._estados

    @property
    def tela(self): #retorna a tela onde o jogo será desenhado
        return self._tela

    @property #retorna o estado atual do jogo
    def estado_atual(self):
        return self._estado_atual

    @estado_atual.setter #metodo que permite mudar de um estado para outro de forma controlada metodos de saida e entrada
    def estado_atual(self, nome_estado):  #ja exite um estado atual
        if self._estado_atual is not None: #chama o metodo sair () finaliza o estado anteiro
            self._estado_atual.sair() #cria uma nova instancia de novo estado
        self._estado_atual = self._estados[nome_estado]() #chama o metodo entrar ()do novo estado
        self._estado_atual.entrar()

    def trocar_estado(self): #controla quando o jogo deve trocar de estado e faz isso de forma segura
        proximo = self._estado_atual.proximo_estado #obtem o nome proximo estado desejado pelo estado atual

        if proximo == "SAIR" or proximo is None: #se o estado atual pediu para sair ou não há priximo estado
            pygame.quit() #encerra o pygame
            exit()  #finaliza o programa

        self.estado_atual = proximo

    def loop(self): #loop principal do jogo
        clock = pygame.time.Clock() #relofio para controlar a taxa de atualização do jogo
        try:
            while True: #loop infinito principal do jogo 
                delta_time = clock.tick(60) / 1000 #limita o 60 FPS e calcula o tempo entre os frames
                eventos = pygame.event.get() #pega tos os eventos do pygame (teclado,mouse)

                for evento in eventos: #se o jogador clicou no botão de fechar janela 
                    if evento.type == pygame.QUIT: #encerra o pygame
                        pygame.quit() #finaliza o programa
                        exit()

                self._estado_atual.processar_eventos(eventos) #o estado atual processa eventos capturados
                self._estado_atual.atualizar(delta_time) #atualiza a logica do estado com base no tempo
                self._estado_atual.desenhar(self._tela) #desenha o estado atual na tela
                pygame.display.flip() #atualiza a tela com o que foi desenhadi

                if self._estado_atual.finalizado: #se tiver termiado
                    self.trocar_estado() #troca para o proximo estado
        except KeyboardInterrupt: #permite ecerrar o jogo com Ctrl+C no terminal
            print("Encerrando o jogo com Ctrl+C.")
            pygame.quit()
            exit()

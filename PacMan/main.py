import pygame
from estados import GerenciadorEstados
from menu_inicial import MenuInicial
from jogo_principal import JogoPrincipal
from pontuacoes import Pontuacoes
from game_over import GameOver
from victory import Victory
from config import *

def main(): #função de entrada do jogo
    pygame.init() #inicializa modulos do pygame necessários 
    tela = pygame.display.set_mode((LARGURA, ALTURA)) #cria a janela do jogo com as dimesões definadas em configurações 
    pygame.display.set_caption(TITULO_JOGO) #define o titulo da janela do jogo (exibido na barra de titulo)

    estados = { #dicionario que mapeia nomes de estados para funções que criam sua instancias 
        "MENU": lambda: MenuInicial(tela), 
        "JOGO": lambda: JogoPrincipal(tela, continuar=False), #estado para comecar um jogo 
        "CONTINUAR": lambda: JogoPrincipal(tela, continuar=True), #estado para continuar um jogo salvo 
        "PONTUACOES": lambda: Pontuacoes(tela), #pontuações salvas 
        "GAME_OVER": lambda: GameOver(tela), #tela de game over 
        "VICTORY": lambda: Victory(tela), #tela de vitoria 
        "SAIR": None, #estado que indica saida de jog 
    }

    gerenciador = GerenciadorEstados(estados, "MENU", tela) #cria o gerenciador de estados, passando o diconario de estados,estado inicial "MENU " e a tela criada  
    gerenciador.loop() #inicia o loop preincial do gerenciador, que mantem o jogo rodando e troca de estados conforme necessário
#se o arquivo for executado diretamente,executa a função main e incia o jogo 
if __name__ == "__main__":
    main()
#cores
PRETO = (0, 0, 0)
AMARELO = (255, 255, 0)
BRANCO = (255, 255, 255)
AZUL = (50, 50, 205)
VERMELHO = (255, 0, 0)
LARANJA = (255, 165, 0)
ROSA = (255, 192, 203)
CIANO = (0, 255, 255)
ROSA_CHOQUE = (255, 105, 180)
AZUL_CLARO = (180, 180, 255)

COR_PAREDE = AZUL
COR_FUNDO = PRETO
COR_BOLINHA = BRANCO
COR_POWER_PELLET = ROSA_CHOQUE
COR_PACMAN = AMARELO
COR_TEXTO_MENU = AMARELO
COR_SELECAO_MENU = VERMELHO #quando o quadrado passa na palavra

#configurações de tela
TITULO_JOGO = "PAC-MAN"
  #o jogo desenha a tela 60 vezes por segundo

#configurações de menu
ESPACO_ITENS_MENU = 50 #Espaço vertical entre os itens do menu
LARGURA_BOTAO = 200 #Largura dos botões do menu
ALTURA_BOTAO = 40 #Altura dos botões do menu
TAMANHO_FONTE_TITULO = 50 #Tamanho da fonte usada para o tiulo do menu
TAMANHO_FONTE_ITENS = 36 #Tamanho da fonte usada para os itens do menu

#connfigurações de jogo
TAMANHO_CELULA = 20  #Tamanho em pixels de cada célula do mapa
PONTOS_BOLINHA = 10  #quant de pontos ganhos ao comer uma bolinha normal
PONTOS_FANTASMA_COMIDO = [200, 400, 800, 1600] 
TEMPO_PISCANDO = 3 #segundos que p pac man piscam antes de voltar ao normal
LARGURA = 31 * TAMANHO_CELULA  #largura total baseda no numero de colunas do mapa
ALTURA = 27 * TAMANHO_CELULA   #altura total baseada no numero de linhas do mapa
FPS = 60

#salvar as pontuações 
ARQUIVO_PONTUACOES = "pontuacoes.txt" #nome do arquivo onde as pontuaçoes seram salvas
ARQUIVO_SAVE = "save_game.dat" #nome do arquivo aonde o estado do jogo será salvo

#simbolos da matriz
SIMBOLOS_MAPA = {
    "#": "parede",
    ".": "bolinha",
    "O": "power_pellet",
    " ": "caminho",
    "P": "pacman_inicial",
    "G": "fantasma_inicial",
    "C": "casa"
}

PONTOS_COMER_FANTASMA = 200  #o primero fantasma que comer vai ter 200 pontos
TEMPO_ASSUSTADO = 6000 #6 segundos que o fantasma fica assutado e  azul


VELOCIDADE_PACMAN = 5 #velocidade do pac man
VELOCIDADE_PACMAN_INVENCIBLE = 8 #velocidade do pac man quando ele está invenível

PONTOS_BOLINHA = 10 #pontos por comer cada bolinha branca
PONTOS_POWER_PELLET = 50  #pontos por comer cada bolinha especial

TEMPO_INVENCIBILIDADE = 6000  #tempo que o pac man pode comer os fantasminhas azul

TEMPO_MORTE = 2000  #tempo de pausa quando o pac man morre 2 segundos

COR_PACMAN = AMARELO            
COR_INVENCIBILIDADE = BRANCO #pac man invencivel
COR_FUNDO = PRETO   
COR_FANTASMA_ASSUSTADO = AZUL 

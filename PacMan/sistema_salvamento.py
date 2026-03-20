import json
import os
from config import ARQUIVO_SAVE, ARQUIVO_PONTUACOES

class SistemaSalvamento:
    @staticmethod
    def salvar_jogo(pacman, mapa, tempo_decorrido):
        """Salva o estado atual do jogo em JSON"""
        dados = {
            'pontuacao': pacman.pontuacao,
            'vidas': pacman.vidas,
            'tempo_decorrido': tempo_decorrido,
            'mapa': mapa.matriz,
            'bolinhas': list(mapa.bolinhas),
            'power_pellets': list(mapa.power_pellets)
        }
        try:
            with open(ARQUIVO_SAVE, 'w') as arquivo:
                json.dump(dados, arquivo)
        except Exception as e:
            print(f"Erro ao salvar jogo: {e}")

    @staticmethod
    def carregar_jogo():
        """Carrega o estado do jogo de um arquivo JSON"""
        if not os.path.exists(ARQUIVO_SAVE):
            return None
        try:
            with open(ARQUIVO_SAVE, 'r') as arquivo:
                return json.load(arquivo)
        except Exception as e:
            print(f"Erro ao carregar jogo: {e}")
            return None

    @staticmethod
    def salvar_tempo_vitoria(nome, tempo_total):
        """Salva nova vitória com tempo"""
        try:
            pontuacoes = SistemaSalvamento.carregar_pontuacoes()
            pontuacoes.append((nome, int(tempo_total)))
            pontuacoes.sort(key=lambda x: x[1])  #menor tempo é melhor
            pontuacoes = pontuacoes[:10]  #top 10 mais rápidos

            with open(ARQUIVO_PONTUACOES, 'w') as arquivo:
                for nome, tempo in pontuacoes:
                    arquivo.write(f"{nome}:{tempo}\n")
            return True
        except Exception as e:
            print(f"Erro ao salvar tempo de vitória: {e}")
            return False

    @staticmethod
    def carregar_pontuacoes():
        if not os.path.exists(ARQUIVO_PONTUACOES):
            return []

        try:
            with open(ARQUIVO_PONTUACOES, 'r') as arquivo:
                pontuacoes = []
                for linha in arquivo.readlines():
                    if ':' in linha:
                        nome, tempo = linha.strip().split(':')
                        pontuacoes.append((nome, int(tempo)))
                return sorted(pontuacoes, key=lambda x: x[1])[:10]
        except Exception as e:
            print(f"Erro ao carregar pontuações: {e}")
            return []
        
    @staticmethod
    def carregar_dados_jogo():
        """Carrega apenas os dados do jogo (pontuação, vidas e tempo)"""
        if not os.path.exists(ARQUIVO_SAVE):
            return None
        
        try:
            with open(ARQUIVO_SAVE, 'r') as arquivo:
                dados = json.load(arquivo)
                return {
                    'pontuacao': dados.get('pontuacao', 0),
                    'vidas': dados.get('vidas', 0),
                    'tempo_decorrido': dados.get('tempo_decorrido', 0)
                }
        except Exception as e:
            print(f"Erro ao carregar dados do jogo: {e}")
            return None
        
    @staticmethod
    def salvar_pontuacao(pontuacao, vidas, tempo_decorrido):
        """Salva uma nova pontuação no ranking (top 10)"""
        try:
            ranking = SistemaSalvamento.carregar_ranking_pontuacoes()
            
            nova_entrada = {
                'pontuacao': pontuacao,
                'vidas': vidas,
                'tempo_decorrido': tempo_decorrido
            }
            ranking.append(nova_entrada)
            
            #ordena pelo critério: maior pontuação -> mais vidas -> menor tempo
            ranking.sort(key=lambda x: (
                -x['pontuacao'],  #quanto maior melhor
                -x['vidas'],     #quanto mais vidas melhor
                x['tempo_decorrido']  #quanto menor tempo melhor
            ))
            
            #mantém apenas as top 10
            ranking = ranking[:10]
            
            #salva no arquivo
            with open('ranking_pontuacoes.dat', 'w') as arquivo:
                json.dump(ranking, arquivo)
                
            return True
        except Exception as e:
            print(f"Erro ao salvar pontuação no ranking: {e}")
            return False

    @staticmethod
    def carregar_ranking_pontuacoes():
        """Carrega o ranking de pontuações (top 10)"""
        try:
            with open('ranking_pontuacoes.dat', 'r') as arquivo:
                return json.load(arquivo)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

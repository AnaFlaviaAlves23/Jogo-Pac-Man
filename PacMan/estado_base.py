''' @abstractmethod marca métodos obrigatórios nas subclasses. 
Se uma subclasse não implementar todos, ela não pode ser instanciada.
Isso previne erros e mantém uma estrutura consistente entre os estados. ''' #força sublcasses a implemtentarem esses métodos. Se esquecer de implementar algum método obrigtório o python gera esse e n teixa instanciar a classe,garante que todo estado siga a msm estrutura (interface)

from abc import ABC, abstractmethod #ABC é a superclasse que transforma sua classe em abstrata.

class Estado(ABC): #defina a classe Estado que herda de ABC 
    def __init__(self): #construtor de classe que é chamado para criar o objeto
        self.proximo_estado = None #nome do próximo estado menu/ jogo /gameover
        self.finalizado = False    #marca se o estado terminou (para troca)
    
    def entrar(self): #entra um estado
        pass #n fazem nada por padrão mas as subclasses podem sobrescrever se quiserem

    def sair(self): #sai um estado
        pass

    @abstractmethod #so pode ser usado dentro de classes abstratas ou seja classes que herdam de ABC 
    def processar_eventos(self, eventos): #trata entradas do usuário (teclado, mouse, blá blá blá)
        pass

    @abstractmethod
    def atualizar(self, delta_time): #atualiza a lógica do jogo com base no tempo (date_time)
        pass

    @abstractmethod
    def desenhar(self, tela): #metodo reposnsálvel por desenhar 
        pass
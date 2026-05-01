class Drone:
    def __init__(self, posicao, energia=100):
        self.posicao = posicao
        self.energia = energia
        self.recursos = []

    def mover(self, nova_posicao, custo):
        self.posicao = nova_posicao
        self.energia -= custo

    def coletar(self, pos):
        self.recursos.append(pos)

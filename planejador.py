from astar import astar


RECOMPENSA_RECURSO = 10


class Planejador:
    def __init__(self, grid, drone, base, recursos):
        self.grid = grid
        self.drone = drone
        self.base = base
        self.recursos_pendentes = list(recursos)
        self.missoes = []  # lista de (caminho_ida, caminho_volta)

    def _melhor_recurso(self):
        melhor = None
        melhor_razao = -1
        melhor_ida = None
        melhor_volta = None
        melhor_custo = None

        for recurso in self.recursos_pendentes:
            caminho_ida, custo_ida = astar(
                self.grid, self.drone.posicao, recurso, self.drone.energia
            )
            if caminho_ida is None:
                continue

            energia_apos_ida = self.drone.energia - custo_ida
            caminho_volta, custo_volta = astar(
                self.grid, recurso, self.base, energia_apos_ida
            )
            if caminho_volta is None:
                continue

            custo_total = custo_ida + custo_volta
            if custo_total == 0:
                continue

            razao = RECOMPENSA_RECURSO / custo_total
            if razao > melhor_razao:
                melhor_razao = razao
                melhor = recurso
                melhor_ida = caminho_ida
                melhor_volta = caminho_volta
                melhor_custo = (custo_ida, custo_volta)

        return melhor, melhor_ida, melhor_volta, melhor_custo

    def planejar(self):
        while self.recursos_pendentes:
            recurso, caminho_ida, caminho_volta, custos = self._melhor_recurso()

            if recurso is None:
                break

            custo_ida, custo_volta = custos
            self.missoes.append((caminho_ida, caminho_volta))

            for pos in caminho_ida[1:]:
                self.drone.mover(pos, self.grid.custo(pos))

            self.drone.coletar(recurso)
            self.recursos_pendentes.remove(recurso)

            for pos in caminho_volta[1:]:
                self.drone.mover(pos, self.grid.custo(pos))

        return self.missoes

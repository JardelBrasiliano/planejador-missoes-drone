from grid import Grid, LIVRE, OBSTACULO, RISCO, RECURSO, BASE
from drone import Drone
from planejador import Planejador
from visualizador import Visualizador

MATRIZ = [
    [BASE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE],
    [LIVRE, LIVRE, OBSTACULO, OBSTACULO, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE],
    [LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, RISCO, RISCO, RECURSO, LIVRE, LIVRE],
    [LIVRE, OBSTACULO, LIVRE, LIVRE, LIVRE, RISCO, RISCO, LIVRE, LIVRE, LIVRE],
    [LIVRE, OBSTACULO, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE],
    [LIVRE, LIVRE, LIVRE, LIVRE, RECURSO, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE],
    [LIVRE, LIVRE, RISCO, RISCO, LIVRE, LIVRE, LIVRE, LIVRE, OBSTACULO, LIVRE],
    [LIVRE, LIVRE, RISCO, RISCO, LIVRE, LIVRE, LIVRE, LIVRE, OBSTACULO, LIVRE],
    [LIVRE, RECURSO, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE],
    [LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE, LIVRE],
]

BASE_POS = (0, 0)
RECURSOS = [(2, 7), (5, 4), (8, 1)]
ENERGIA_INICIAL = 100


def main():
    grid = Grid(MATRIZ)
    drone = Drone(posicao=BASE_POS, energia=ENERGIA_INICIAL)
    planejador = Planejador(grid, drone, BASE_POS, RECURSOS)

    missoes = planejador.planejar()

    visualizador = Visualizador(grid, BASE_POS, RECURSOS)
    visualizador.rodar(missoes, ENERGIA_INICIAL)


if __name__ == "__main__":
    main()

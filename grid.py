LIVRE = 0
OBSTACULO = 1
RISCO = 2
RECURSO = 3
BASE = 4

CUSTO = {
    LIVRE: 1,
    RISCO: 3,
    RECURSO: 1,
    BASE: 0,
}


class Grid:
    def __init__(self, matriz):
        self.matriz = matriz
        self.linhas = len(matriz)
        self.colunas = len(matriz[0])

    def celula(self, pos):
        r, c = pos
        return self.matriz[r][c]

    def custo(self, pos):
        tipo = self.celula(pos)
        return CUSTO.get(tipo, 1)

    def vizinhos(self, pos):
        r, c = pos
        candidatos = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
        resultado = []
        for nr, nc in candidatos:
            if 0 <= nr < self.linhas and 0 <= nc < self.colunas:
                if self.matriz[nr][nc] != OBSTACULO:
                    resultado.append((nr, nc))
        return resultado

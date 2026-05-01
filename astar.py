import heapq


def heuristica(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, inicio, destino, energia_disponivel):
    # (f, g, posicao, caminho)
    heap = [(heuristica(inicio, destino), 0, inicio, [inicio])]
    visitados = {}

    while heap:
        f, g, pos, caminho = heapq.heappop(heap)

        if pos in visitados and visitados[pos] <= g:
            continue
        visitados[pos] = g

        if pos == destino:
            return caminho, g

        for vizinho in grid.vizinhos(pos):
            custo_vizinho = grid.custo(vizinho)
            novo_g = g + custo_vizinho

            if novo_g > energia_disponivel:
                continue

            if vizinho in visitados and visitados[vizinho] <= novo_g:
                continue

            novo_f = novo_g + heuristica(vizinho, destino)
            heapq.heappush(heap, (novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, 0

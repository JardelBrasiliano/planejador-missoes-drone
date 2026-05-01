# Projeto: Planejador de Missões para Drone

# INTCOMP — IFCE 2026.1 — Tema 4

## Objetivo

Sistema que planeja missões para um drone em ambiente hostil,
maximizando recursos coletados e minimizando risco, com energia limitada.

## Stack

- Python 3
- pygame (visualização)
- heapq (fila de prioridade para o A\*)

## Estrutura

drone_projeto/
├── .claude/CLAUDE.md → este arquivo
├── grid.py → mapa, células, vizinhos, custo
├── drone.py → estado do drone (posição, energia, recursos)
├── astar.py → algoritmo A\* com restrição de energia
├── planejador.py → sequência de missões (estratégia greedy)
├── visualizador.py → pygame: animação e painel de status
└── main.py → cenário de demo, ponto de entrada

## Tipos de célula (grid.py)

0 = livre (custo 1)
1 = obstáculo (intransponível)
2 = zona risco (custo 3, probabilidade de abate)
3 = recurso (objetivo da missão)
4 = base (partida e retorno)

## Estado do drone

(posição: tuple(linha, col), energia: int, recursos_coletados: list)

## Algoritmo principal

A\* com f(n) = g(n) + h(n)

- g(n): custo real acumulado (energia gasta)
- h(n): distância Manhattan até o destino
- Poda: estados com energia <= 0 são descartados

## Planejador de missões

Greedy: a cada iteração escolhe o recurso com maior razão recompensa/custo
Restrição: só aceita missão se energia for suficiente para ida + volta

## Apresentação

Data: 05/05/2026
Tempo: 20 minutos (inclui demo ao vivo)
Demo padrão: grid 10x10, 3 recursos, 2 zonas de risco

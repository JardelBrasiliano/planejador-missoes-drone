# Plano de Implementação — Drone Missões

## O que o professor quer

- Ambiente modelado como grafo (grid)
- Estado: posição, energia, recursos coletados
- Função de custo e recompensa
- Busca heurística (A\*)
- Simulação funcionando

---

## Estrutura de arquivos (fechada, não muda)

```
drone_projeto/
├── grid.py          → define o mapa como matriz + função de vizinhos
├── drone.py         → estado do drone (posição, energia, lista de recursos)
├── astar.py         → A* que retorna o caminho ou None se sem energia
├── planejador.py    → greedy: escolhe próximo recurso, chama A*, atualiza estado
├── visualizador.py  → pygame: desenha grid + animação do drone + painel lateral
└── main.py          → monta o cenário fixo e roda tudo
```

---

## O grid

Matriz 10×10, valores fixos no `main.py`:

| Valor | Significado   | Custo de passagem |
| ----- | ------------- | ----------------- |
| 0     | Livre         | 1                 |
| 1     | Obstáculo     | intransponível    |
| 2     | Zona de risco | 3                 |
| 3     | Recurso       | 1 (coletável)     |
| 4     | Base do drone | 0                 |

Não há geração aleatória. O mapa é um array estático declarado no `main.py`.

---

## Estado do drone

```python
# drone.py
posicao: tuple(linha, col)
energia: int          # começa em 100, cada célula gasta custo
recursos: list        # lista de tuplas das posições coletadas
```

---

## A\* (astar.py)

```
f(n) = g(n) + h(n)

g(n) = energia gasta até n
h(n) = distância Manhattan até o destino
poda  = descarta se energia <= 0
```

Retorna: lista de posições `[(r,c), ...]` ou `None` se impossível.

---

## Planejador (planejador.py)

Loop greedy simples:

```
enquanto existir recurso acessível:
    para cada recurso restante:
        custo_ida  = A*(posicao_atual → recurso)
        custo_volta = A*(recurso → base)
        razao = recompensa / (custo_ida + custo_volta)
    escolhe recurso com maior razão
    se energia >= custo_ida + custo_volta:
        executa missão, coleta recurso, volta para base
    senão:
        para (sem energia suficiente para nenhum recurso)
```

---

## Visualizador (visualizador.py)

- Janela pygame 700×500
- Grid desenhado à esquerda (60px por célula)
- Painel lateral direito com: energia atual, recursos coletados, missão ativa
- Drone animado célula a célula com delay de 150ms

Cores:
| Célula | Cor |
|------------|------------|
| Livre | Branco |
| Obstáculo | Preto |
| Risco | Laranja |
| Recurso | Verde |
| Base | Azul |
| Drone | Vermelho |
| Caminho | Amarelo |

---

## main.py — cenário fixo para a demo

- Grid 10×10 declarado como lista de listas
- Base na posição (0, 0)
- 3 recursos nas posições (2,7), (5,4), (8,1)
- 2 zonas de risco em faixas definidas
- Energia inicial: 100
- Instancia Drone + Planejador + Visualizador e chama `visualizador.rodar()`

---

## Ordem de desenvolvimento

1. `grid.py` — classe Grid com `vizinhos()` e `custo()`
2. `drone.py` — dataclass simples do estado
3. `astar.py` — A\* retornando caminho
4. `planejador.py` — loop greedy usando A\*
5. `main.py` — cenário estático + execução
6. `visualizador.py` — pygame por último, depois de tudo funcionar no terminal

---

## O que NÃO vai ter (fora do escopo)

- Geração aleatória de mapa
- Múltiplos drones
- Persistência / banco de dados
- Testes automatizados
- Configuração por arquivo externo

# Planejador de Missões para Drone

Um drone com energia limitada precisa coletar recursos em um mapa com obstáculos e áreas de risco, e sempre voltar para a base. Este projeto calcula o caminho de cada missão e a ordem em que elas acontecem.

![Drone coletando três recursos e voltando para a base](assets/demo.gif)

No cenário da demonstração, o drone começa com 100 de energia, coleta os 3 recursos e termina com 49.

## Como funciona

**1. O mapa é uma grade, e cada célula tem um custo de energia.**

| Célula | Custo |
|---|---|
| Livre ou recurso | 1 |
| Área de risco | 3 |
| Base | 0 |
| Obstáculo | não passa |

Como a área de risco custa mais, o drone só passa por ela quando desviar sai mais caro.

**2. O A\* acha o caminho mais barato.** A heurística é a distância Manhattan. Caminhos que gastam mais energia do que o drone tem são descartados durante a busca.

**3. Uma estratégia gulosa escolhe a próxima missão.** Para cada recurso que falta, o planejador soma o custo da ida e da volta e escolhe o de melhor recompensa por energia gasta. A missão só acontece se a energia der para ir e voltar.

### Limitação

A escolha gulosa é rápida, mas não garante a melhor ordem possível entre as missões. O drone também volta para a base depois de cada recurso, em vez de coletar vários na mesma viagem.

## Como rodar

Precisa de Python 3.10 ou mais novo.

```bash
git clone https://github.com/JardelBrasiliano/planejador-missoes-drone.git
cd planejador-missoes-drone

python3 -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt

python main.py
```

Aperte `Esc` para fechar. Para testar outro cenário, mude o mapa, os recursos e a energia inicial em `main.py`.

## Estrutura

| Arquivo | O que faz |
|---|---|
| `main.py` | Monta o cenário e inicia a demonstração |
| `grid.py` | Mapa, vizinhos e custo de cada célula |
| `astar.py` | Busca A\* com limite de energia |
| `planejador.py` | Escolhe a ordem das missões |
| `drone.py` | Posição, energia e recursos coletados |
| `visualizador.py` | Animação e painel em pygame |

## Contexto

Trabalho da disciplina de Inteligência Computacional, Engenharia de Computação, IFCE, 2026.1.

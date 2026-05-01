# Planejador de Missões para Drone

Projeto acadêmico — INTCOMP · IFCE 2026.1 · Tema 4

Sistema que planeja missões para um drone em ambiente hostil, maximizando recursos coletados e minimizando risco com energia limitada.

---

## Pré-requisitos

- **Python 3.10+** — já inclui `venv` e `pip` nativamente

---

## Como iniciar

```bash
# Clone ou acesse a pasta do projeto
cd drone_projeto

# Crie o ambiente virtual
python -m venv .venv

# Instale as dependências
.venv/bin/pip install pygame

# Execute o projeto
.venv/bin/python main.py
```

---

## Estrutura rápida

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Ponto de entrada — cenário de demo |
| `grid.py` | Mapa, células, vizinhos e custo |
| `drone.py` | Estado do drone (posição, energia, recursos) |
| `astar.py` | Algoritmo A* com restrição de energia |
| `planejador.py` | Estratégia greedy de sequência de missões |
| `visualizador.py` | Animação e painel de status via pygame |

# Drone Mission Planner

A drone with limited energy has to collect resources on a map with obstacles and risky areas, and always get back to base. This project finds the path for each mission and decides which mission comes next.

![Drone collecting three resources and returning to base](assets/demo.gif)

In this demo, the drone starts with 100 energy, collects all 3 resources and ends with 49.

> Red: drone. Yellow: path. Green: resource. Orange: risky area. Black: obstacle.

## How it works

**1. The map is a grid, and each cell costs energy.**

| Cell | Cost |
|---|---|
| Free or resource | 1 |
| Risky area | 3 |
| Base | 0 |
| Obstacle | blocked |

Risky areas cost more, so the drone only crosses one when going around it would cost more.

**2. A\* finds the cheapest path.** It uses Manhattan distance as the heuristic. Paths that need more energy than the drone has are dropped during the search.

**3. A greedy strategy picks the next mission.** For each resource left, the planner adds the cost of going and coming back, then picks the one with the best reward for the energy spent. A mission only starts if there is enough energy for the round trip.

### Limits

The greedy choice is fast, but it does not always find the best order of missions. The drone also goes back to base after each resource, instead of collecting more than one per trip.

## Run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/JardelBrasiliano/planejador-missoes-drone.git
cd planejador-missoes-drone

python3 -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt

python main.py
```

Press `Esc` to close. To try another scenario, change the map, the resources and the starting energy in `main.py`.

## Files

| File | What it does |
|---|---|
| `main.py` | Sets up the scenario and starts the demo |
| `grid.py` | Map, neighbors and the cost of each cell |
| `astar.py` | A\* search with an energy limit |
| `planejador.py` | Picks the order of the missions |
| `drone.py` | Position, energy and collected resources |
| `visualizador.py` | Animation and side panel, with pygame |

The code and the demo screen are in Portuguese.

## About

Team project for the Computational Intelligence course, Computer Engineering, IFCE (Brazil), 2026.

## License

[MIT](LICENSE)

# Conway's Game of Life

A Python implementation of **Conway's Game of Life** built using **Pygame**. This project simulates the famous cellular automaton where simple rules lead to complex and fascinating patterns.

## Features

* Interactive grid
* Toggle cells using mouse clicks
* ▶️ Play/Pause simulation
* 🧹 Clear the entire grid
* Smooth simulation loop using Pygame
* Easy-to-understand and beginner-friendly code

## Rules of Conway's Game of Life

Each cell on the grid is either **Alive** or **Dead**. During every generation, the following rules are applied:

1. Any live cell with fewer than **2** live neighbors dies (underpopulation).
2. Any live cell with **2 or 3** live neighbors survives.
3. Any live cell with more than **3** live neighbors dies (overpopulation).
4. Any dead cell with exactly **3** live neighbors becomes alive (reproduction).

These simple rules create surprisingly complex and beautiful patterns.

## Technologies Used

* Python 3
* Pygame

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/conways-game-of-life.git
```

2. Navigate to the project folder:

```bash
cd conways-game-of-life
```

3. Install Pygame:

```bash
pip install pygame
```

4. Run the program:

```bash
python main.py
```

## Controls

| Action       | Control                           |
| ------------ | --------------------------------- |
| Toggle Cell  | Left Mouse Click                  |
| Play / Pause | Space Bar                         |
| Clear Grid   | C *(or your assigned key/button)* |

> Replace the control above if you use a different key for clearing the grid.

## Project Structure

```
├── main.py
├── README.md
└── assets/ (optional)
```

## Future Improvements

* Zoom In / Zoom Out
* Camera/Panning support
* Adjustable simulation speed
* Random grid generation
* Pattern library (Glider, Gosper Gun, Pulsar, etc.)
* Infinite grid support
* Save and load patterns

## About

This project was created as a learning exercise to explore:

* Cellular Automata
* Conway's Game of Life
* Pygame
* Event handling
* Game loops
* Grid-based simulations

## License

This project is open-source and available under the MIT License.

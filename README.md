## Pacman Game

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pygame](https://img.shields.io/badge/Library-Pygame-green)
![Architecture](https://img.shields.io/badge/Architecture-OOP-orange)

![Gameplay Demo](gameplay_demo.png)

A grid-based Pacman simulation built in Python using the **Pygame** library. This project demonstrates Object-Oriented Programming (OOP) principles, collision detection, and basic AI pathfinding.

---

## Key Features

* **Smart AI Enemy:** The Ghost utilizes a Manhattan Distance algorithm. It wanders randomly when far away but enters a "Hunting Mode" to relentlessly pursue Pacman when within 4 tiles.
* **Custom Rendering:** Bypasses static assets by mathematically drawing dynamic shapes (like Pacman’s animated mouth and the arcade-style ghost) using Pygame's polygon and circle rendering.
* **Matrix-Based Level Design:** The game board is dynamically generated from a 2D array of strings, allowing for easy level editing (e.g., 'W' for walls, '.' for dots, 'P' for player).
* **Collision Detection:** Implements robust logic to handle walls, dot consumption, and ghost-player interactions, ensuring accurate grid-movement collision.

---

## Class Architecture

The code follows the **Single Responsibility Principle (SRP)**, separating logic into four distinct entities:



```mermaid
classDiagram
    Game --> Board
    Game --> Pacman
    Game --> Ghost
    
    class Game{
        +run()
        +handle_events()
        +check_collisions()
    }
    class Board{
        +is_wall[][]
        +has_dot[][]
        +is_valid_move(x, y)
        +draw()
    }
    class Pacman{
        +x, y, direction
        +move(dx, dy, board)
        +draw()
    }
    class Ghost{
        +x, y
        +update_ai(target_x, target_y, board)
        +draw()
    }
```

---

## Controls

| Action         | Key                  |
| :------------- | :------------------- |
| **Move Up** | ⬆️ Arrow Key Up    |
| **Move Down** | ⬇️ Arrow Key Down  |
| **Move Left** | ⬅️ Arrow Key Left  |
| **Move Right** | ➡️ Arrow Key Right |

---

## How to Run

Follow these steps to get the game running on your local machine:

### 1. Clone the repository

```bash
git clone https://github.com/jelicandela/Pacman-Game.git
```

### 2. Install Pygame

Ensure you have Python installed, then run:
```bash
pip install pygame
```

### 3. Run the Game

```bash
python PacmanGame.py
```

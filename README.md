# 🕹️ Pacman Game

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pygame](https://img.shields.io/badge/Library-Pygame-green)
![Architecture](https://img.shields.io/badge/Architecture-OOP-orange)

![Gameplay Demo](gameplay_demo.png)

A grid-based Pacman simulation built entirely in Python using the **Pygame** library. This project was recently refactored from a procedural script into a clean, **Object-Oriented Architecture** to demonstrate production-ready Python principles, encapsulation, and type hinting.

## 🚀 Key Features

* **Smart AI Enemy:** The Ghost utilizes **Manhattan Distance** algorithms to calculate paths. It wanders randomly when far away, but enters a ruthless "Hunting Mode" when Pacman gets within 4 squares.
* **Custom Rendering:** Bypasses static image assets by mathematically drawing dynamic shapes (like Pacman's animated, directional mouth and the multi-layered arcade ghost) using Pygame polygon and circle rendering.
* **Matrix-Based Level Design:** The game board is dynamically generated from a 2D array of strings, making level editing as simple as typing `W` for walls and `.` for dots.
* **Collision Detection:** Prevents wall clipping and perfectly handles simultaneous grid-movement overlapping (the "Crossing Paths" problem).

## 🏗️ Class Architecture

The code strictly follows the **Single Responsibility Principle (SRP)**, split into four distinct entities:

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

## 🎮 Controls

| Action | Key |
| :--- | :--- |
| **Move Up** | ⬆️ Arrow Key Up |
| **Move Down** | ⬇️ Arrow Key Down |
| **Move Left** | ⬅️ Arrow Key Left |
| **Move Right** | ➡️ Arrow Key Right |

---

## 💻 How to Run

Follow these steps to get the game running on your local machine:

### 1. Clone the repository
```bash
git clone [https://github.com/jelicandela/Pacman-Game.git]

### 2. Install Pygame

Ensure you have Python installed, then run:
```bash
pip install pygame

### 3. Run the Game
```bash
python pacman.py

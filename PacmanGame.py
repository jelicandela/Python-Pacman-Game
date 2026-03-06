"""
Simple Pacman Game
Demonstrates Object-Oriented Programming, Encapsulation, Type Hinting, and Game State Management.

Author: Andela Jelic
"""

import pygame as pg
import sys
import random

# Constants
WINDOW_WIDTH = 600
GRID_HEIGHT = 400
UI_HEIGHT = 50
WINDOW_HEIGHT = GRID_HEIGHT + UI_HEIGHT  
CELL_SIZE = 50

NUM_COLS = WINDOW_WIDTH // CELL_SIZE
NUM_ROWS = GRID_HEIGHT // CELL_SIZE

# Colors
COLOR_BG = pg.Color("gray")
COLOR_WALL = pg.Color("darkblue")
COLOR_UI_BAR = pg.Color("black")
COLOR_DOT = pg.Color("white")
COLOR_PACMAN = pg.Color("yellow")
COLOR_GHOST = pg.Color("red")
COLOR_TEXT = pg.Color("white")
COLOR_WIN_BG = pg.Color("black")

LEVEL_MAP = [
    "W W W W W W W W W W W W",
    "W . . . . W . . . . G W",
    "W . W W . W . W W W . W",
    "W . W . . . . . . W . W",
    "W . W . W W W W . W . W",
    "W . . . . P . . . . . W",
    "W . W W W W W W W W W W",
    "W W W W W W W W W W W W"
]

class Board:
    """Manages the grid, walls, dots, and drawing the environment."""
    def __init__(self, layout: list[str]):
        self.has_dot = [[False for _ in range(NUM_ROWS)] for _ in range(NUM_COLS)]
        self.is_wall = [[False for _ in range(NUM_ROWS)] for _ in range(NUM_COLS)]
        self.total_dots = 0
        self.max_dots = 0
        
        # Parsing the map to setup walls and dots
        for y in range(NUM_ROWS):
            row_chars = layout[y].split() 
            for x in range(NUM_COLS):
                char = row_chars[x]
                if char == 'W':
                    self.is_wall[x][y] = True
                elif char == '.':
                    self.has_dot[x][y] = True
                    self.total_dots += 1
                    
        self.max_dots = self.total_dots

    def is_valid_move(self, x: int, y: int) -> bool:
        """Checks if a coordinate is within bounds and not a wall."""
        if 0 <= x < NUM_COLS and 0 <= y < NUM_ROWS:
            return not self.is_wall[x][y]
        return False

    def draw(self, window: pg.Surface):
        """Draws the walls and remaining dots."""
        for x in range(NUM_COLS):
            for y in range(NUM_ROWS):
                center_x = x * CELL_SIZE + CELL_SIZE // 2
                center_y = y * CELL_SIZE + CELL_SIZE // 2 + UI_HEIGHT
                
                if self.is_wall[x][y]:
                    wall_rect = (x * CELL_SIZE, y * CELL_SIZE + UI_HEIGHT, CELL_SIZE, CELL_SIZE)
                    pg.draw.rect(window, COLOR_WALL, wall_rect)
                elif self.has_dot[x][y]:
                    pg.draw.circle(window, COLOR_DOT, (center_x, center_y), 5)


class Pacman:
    """Manages the player's position, direction, and rendering."""
    def __init__(self, start_x: int, start_y: int):
        self.x = start_x
        self.y = start_y
        self.direction = "RIGHT"

    def move(self, dx: int, dy: int, direction: str, board: Board) -> bool:
        """Attempts to move Pacman. Returns True if successful."""
        new_x, new_y = self.x + dx, self.y + dy
        if board.is_valid_move(new_x, new_y):
            self.x, self.y = new_x, new_y
            self.direction = direction
            return True
        return False

    def draw(self, window: pg.Surface):
        """Draws Pacman with an animated mouth facing the current direction."""
        center_x = self.x * CELL_SIZE + CELL_SIZE // 2
        center_y = self.y * CELL_SIZE + CELL_SIZE // 2 + UI_HEIGHT
        radius = CELL_SIZE // 3
        
        pg.draw.circle(window, COLOR_PACMAN, (center_x, center_y), radius)
        
        # Drawing the mouth
        if self.direction == "RIGHT":
            pts = [(center_x, center_y), (center_x + radius, center_y - radius), (center_x + radius, center_y + radius)]
        elif self.direction == "LEFT":
            pts = [(center_x, center_y), (center_x - radius, center_y - radius), (center_x - radius, center_y + radius)]
        elif self.direction == "UP":
            pts = [(center_x, center_y), (center_x - radius, center_y - radius), (center_x + radius, center_y - radius)]
        else: # DOWN
            pts = [(center_x, center_y), (center_x - radius, center_y + radius), (center_x + radius, center_y + radius)]
            
        pg.draw.polygon(window, COLOR_BG, pts)


class Ghost:
    """Manages the enemy's hunting logic and rendering."""
    def __init__(self, start_x: int, start_y: int):
        self.x = start_x
        self.y = start_y

    def update_ai(self, target_x: int, target_y: int, board: Board):
        """Hunts Pacman if within 4 tiles, otherwise moves randomly."""
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)] 
        valid_moves = []
        
        for dx, dy in directions:
            new_x, new_y = self.x + dx, self.y + dy
            if board.is_valid_move(new_x, new_y):
                valid_moves.append((new_x, new_y))
                
        if not valid_moves:
            return 
            
        distance_to_target = abs(target_x - self.x) + abs(target_y - self.y)
        
        if distance_to_target <= 4:
            # Hunting Mode
            best_move = valid_moves[0]
            min_dist = 999
            for mx, my in valid_moves:
                dist = abs(target_x - mx) + abs(target_y - my)
                if dist < min_dist:
                    min_dist = dist
                    best_move = (mx, my)
            self.x, self.y = best_move
        else:
            # Random Wandering Mode
            self.x, self.y = random.choice(valid_moves)

    def draw(self, window: pg.Surface):
        """Draws the ghost."""
        center_x = self.x * CELL_SIZE + CELL_SIZE // 2
        center_y = self.y * CELL_SIZE + CELL_SIZE // 2 + UI_HEIGHT
        radius = CELL_SIZE // 3
        
        pg.draw.circle(window, COLOR_GHOST, (center_x, center_y - 2), radius)
        pg.draw.rect(window, COLOR_GHOST, (center_x - radius, center_y - 2, radius * 2, radius + 2))
        pg.draw.circle(window, pg.Color("white"), (center_x - 6, center_y - 4), 3)
        pg.draw.circle(window, pg.Color("white"), (center_x + 6, center_y - 4), 3)


class Game:
    """The Main Controller managing state, event loops, and orchestration."""
    def __init__(self):
        pg.init()  
        pg.display.set_caption("Pacman Game") 
        self.window = pg.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        
        pg.font.init()
        self.score_font = pg.font.SysFont("Arial", 24, bold=True)
        self.message_font = pg.font.SysFont("Arial", 48, bold=True)
        pg.key.set_repeat(200, 150)

        self.board = Board(LEVEL_MAP)
        
        # Finding start positions dynamically
        px, py, gx, gy = 0, 0, 0, 0
        for y, row in enumerate(LEVEL_MAP):
            chars = row.split()
            for x, char in enumerate(chars):
                if char == 'P': px, py = x, y
                elif char == 'G': gx, gy = x, y
                    
        self.pacman = Pacman(px, py)
        self.ghost = Ghost(gx, gy)

        self.game_won = False
        self.game_over = False
        self.is_running = True
        self.needs_redraw = True

    def check_collisions(self) -> bool:
        """Returns True if the game ends during this check."""
        # Ghost Collision
        if self.pacman.x == self.ghost.x and self.pacman.y == self.ghost.y:
            self.game_over = True
            return True
            
        # Dot Collision
        if self.board.has_dot[self.pacman.x][self.pacman.y]:
            self.board.has_dot[self.pacman.x][self.pacman.y] = False 
            self.board.total_dots -= 1 
            if self.board.total_dots == 0:
                self.game_won = True
                return True
        return False

    def handle_events(self):
        """Processes input and triggers movement."""
        event = pg.event.wait()
        
        if event.type == pg.QUIT: 
            self.is_running = False
            return
            
        if self.game_won or self.game_over:
            if event.type == pg.KEYDOWN:
                self.is_running = False
            return

        if event.type == pg.KEYDOWN:
            moved = False
            if event.key == pg.K_LEFT:   moved = self.pacman.move(-1, 0, "LEFT", self.board)
            elif event.key == pg.K_RIGHT: moved = self.pacman.move(1, 0, "RIGHT", self.board)
            elif event.key == pg.K_UP:    moved = self.pacman.move(0, -1, "UP", self.board)
            elif event.key == pg.K_DOWN:  moved = self.pacman.move(0, 1, "DOWN", self.board)

            if moved:
                self.needs_redraw = True
                if self.check_collisions(): return # Stoping if stepped on ghost
                
                self.ghost.update_ai(self.pacman.x, self.pacman.y, self.board)
                self.check_collisions() # Checking if ghost stepped on pacman

    def draw_ui(self):
        """Draws the top score bar."""
        pg.draw.rect(self.window, COLOR_UI_BAR, (0, 0, WINDOW_WIDTH, UI_HEIGHT))
        current_score = self.board.max_dots - self.board.total_dots
        score_surface = self.score_font.render(f"Score: {current_score}", True, COLOR_TEXT)
        self.window.blit(score_surface, (10, (UI_HEIGHT - score_surface.get_height()) // 2))

    def draw_end_screen(self):
        """Draws the Win/Loss overlay."""
        self.window.fill(COLOR_WIN_BG)
        color = COLOR_PACMAN if self.game_won else COLOR_GHOST
        text = "YOU WIN!" if self.game_won else "GAME OVER"
        
        main_text = self.message_font.render(text, True, color)
        score_text = self.score_font.render(f"Final Score: {self.board.max_dots - self.board.total_dots} / {self.board.max_dots}", True, COLOR_TEXT)
        
        self.window.blit(main_text, main_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30)))
        self.window.blit(score_text, score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 30)))

    def run(self):
        """The main game loop."""
        while self.is_running:
            if self.needs_redraw:
                if self.game_won or self.game_over:
                    self.draw_end_screen()
                else:
                    self.window.fill(COLOR_BG)
                    self.draw_ui()
                    self.board.draw(self.window)
                    self.pacman.draw(self.window)
                    self.ghost.draw(self.window)
                    
                pg.display.update() 
                self.needs_redraw = False
                
                if self.game_won or self.game_over:
                    pg.time.delay(3000)
                    pg.event.clear()

            self.handle_events()

        pg.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()

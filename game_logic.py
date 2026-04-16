import json
import os
import pygame
from tetromino import Tetromino
from constants import (GRID_WIDTH, GRID_HEIGHT, BLACK, 
                       SCORE_SINGLE, SCORE_DOUBLE, SCORE_TRIPLE, SCORE_TETRIS,
                       LINES_PER_LEVEL, INITIAL_FALL_SPEED_MS, SPEED_DECREMENT_PER_LEVEL, MIN_FALL_SPEED_MS)

HIGHSCORE_FILE = "highscore.json"

class Game:
    def __init__(self):
        self.grid = self.create_grid()
        self.current_piece = self.get_new_piece()
        self.next_piece = self.get_new_piece()
        
        self.score = 0
        self.target_high_score = self.load_highscore()
        self.high_score = self.target_high_score
        
        self.level = 1
        self.lines_cleared = 0
        
        self.game_over = False
        
        # Time tracking
        self.start_ticks = pygame.time.get_ticks()
        self.played_time_ms = 0
        
        # Fall speed
        self.fall_speed_ms = INITIAL_FALL_SPEED_MS

    def create_grid(self, locked_positions={}):
        grid = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if (j, i) in locked_positions:
                    col = locked_positions[(j, i)]
                    grid[i][j] = col
        return grid

    def update_grid(self, locked_positions):
        self.grid = self.create_grid(locked_positions)

    def get_new_piece(self):
        # Spawn roughly at top middle (column 5 - an offset of 2 brings 5x5 center to middle)
        return Tetromino(GRID_WIDTH // 2 - 2, 0)
        
    def load_highscore(self):
        if os.path.exists(HIGHSCORE_FILE):
            try:
                with open(HIGHSCORE_FILE, "r") as f:
                    data = json.load(f)
                    return data.get("highscore", 0)
            except Exception:
                return 0
        return 0

    def save_highscore(self):
        if self.score > self.target_high_score:
            self.high_score = self.score
            with open(HIGHSCORE_FILE, "w") as f:
                json.dump({"highscore": self.high_score}, f)

    def valid_space(self, piece, grid):
        accepted_pos = [[(j, i) for j in range(GRID_WIDTH) if grid[i][j] == BLACK] for i in range(GRID_HEIGHT)]
        accepted_pos = [j for sub in accepted_pos for j in sub]

        formatted = piece.get_formatted_shape()

        for i, line in enumerate(formatted):
            row = list(line)
            for j, column in enumerate(row):
                if column == '0':
                    pos = (piece.x + j, piece.y + i)
                    if pos not in accepted_pos:
                        # y < 0 is true when the piece originates above the screen, allowed
                        if pos[1] > -1:
                            return False
        return True

    def check_lost(self, locked_positions):
        for pos in locked_positions:
            x, y = pos
            if y < 1:
                return True
        return False

    def convert_shape_format(self, piece):
        positions = []
        format = piece.get_formatted_shape()

        for i, line in enumerate(format):
            row = list(line)
            for j, column in enumerate(row):
                if column == '0':
                    positions.append((piece.x + j, piece.y + i))

        return positions

    def clear_rows(self, locked_positions):
        increment = 0
        
        # Sort rows backwards
        for i in range(GRID_HEIGHT - 1, -1, -1):
            row = self.grid[i]
            if BLACK not in row:
                increment += 1
                ind = i
                for j in range(GRID_WIDTH):
                    try:
                        del locked_positions[(j, i)]
                    except:
                        continue

        if increment > 0:
            # Shift everything above down
            # Need to create list to avoid modifying during iteration
            for key in sorted(list(locked_positions), key=lambda x: x[1])[::-1]:
                x, y = key
                if y < ind:
                    newKey = (x, y + increment)
                    locked_positions[newKey] = locked_positions.pop(key)
                    
            self.lines_cleared += increment
            
            # Level Up Logic
            self.level = 1 + (self.lines_cleared // LINES_PER_LEVEL)
            self.fall_speed_ms = max(MIN_FALL_SPEED_MS, INITIAL_FALL_SPEED_MS - ((self.level - 1) * SPEED_DECREMENT_PER_LEVEL))
            
            # Score Calculation (multiplied by level)
            if increment == 1:
                self.score += SCORE_SINGLE * self.level
            elif increment == 2:
                self.score += SCORE_DOUBLE * self.level
            elif increment == 3:
                self.score += SCORE_TRIPLE * self.level
            elif increment == 4:
                self.score += SCORE_TETRIS * self.level

            if self.score > self.high_score:
                self.high_score = self.score

        return increment

    def update_time(self):
        if not self.game_over:
            self.played_time_ms = pygame.time.get_ticks() - self.start_ticks

    def get_time_string(self):
        seconds = self.played_time_ms // 1000
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes:02d}:{seconds:02d}"

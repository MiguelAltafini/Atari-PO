import pygame
from constants import (SCREEN_WIDTH, SCREEN_HEIGHT, BLOCK_SIZE, GRID_WIDTH, GRID_HEIGHT,
                       BLACK, WHITE, GRID_COLOR, UI_TEXT_COLOR, SIDEBAR_WIDTH, FPS)
from game_logic import Game

pygame.init()
pygame.font.init()

# Fonts (Monospace console style as requested)
font_path = pygame.font.match_font('consolas') or pygame.font.match_font('couriernew') or pygame.font.get_default_font()
MAIN_FONT = pygame.font.Font(font_path, 20)
TITLE_FONT = pygame.font.Font(font_path, 30)
LABEL_FONT = pygame.font.Font(font_path, 16)

WIN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Atari Tetris - Python Retro Edition')

def draw_text_middle(surface, text, size, color):
    font = pygame.font.Font(font_path, size)
    label = font.render(text, 1, color)
    surface.blit(label, (SCREEN_WIDTH / 2 - (label.get_width() / 2), SCREEN_HEIGHT / 2 - (label.get_height() / 2)))

def draw_grid(surface):
    for i in range(GRID_HEIGHT):
        pygame.draw.line(surface, GRID_COLOR, (0, i * BLOCK_SIZE), (GRID_WIDTH * BLOCK_SIZE, i * BLOCK_SIZE))
        for j in range(GRID_WIDTH):
            pygame.draw.line(surface, GRID_COLOR, (j * BLOCK_SIZE, 0), (j * BLOCK_SIZE, GRID_HEIGHT * BLOCK_SIZE))

def draw_window(surface, game, locked_positions):
    surface.fill(BLACK)

    # Draw existing blocks
    for i in range(len(game.grid)):
        for j in range(len(game.grid[i])):
            color = game.grid[i][j]
            if color != BLACK:
                pygame.draw.rect(surface, color, (j * BLOCK_SIZE, i * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE), 0)

    # Draw active piece
    shape = game.convert_shape_format(game.current_piece)
    for i in range(len(shape)):
        x, y = shape[i]
        if y > -1:
            pygame.draw.rect(surface, game.current_piece.color, (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE), 0)

    draw_grid(surface)
    
    # Draw right border (Separation Grid | UI)
    pygame.draw.rect(surface, WHITE, ((GRID_WIDTH * BLOCK_SIZE), 0, 2, SCREEN_HEIGHT))

    # --- Draw UI Sidebar ---
    start_x = GRID_WIDTH * BLOCK_SIZE + 20
    
    # Title
    label = TITLE_FONT.render('TETRIS', 1, WHITE)
    surface.blit(label, (start_x + (SIDEBAR_WIDTH/2 - label.get_width()/2) - 10, 20))
    
    # High Score
    label = LABEL_FONT.render('HIGH SCORE', 1, UI_TEXT_COLOR)
    surface.blit(label, (start_x, 100))
    label = MAIN_FONT.render(f"{game.high_score}", 1, WHITE)
    surface.blit(label, (start_x, 125))
    
    # Score
    label = LABEL_FONT.render('SCORE', 1, UI_TEXT_COLOR)
    surface.blit(label, (start_x, 180))
    label = MAIN_FONT.render(f"{game.score}", 1, WHITE)
    surface.blit(label, (start_x, 205))
    
    # Level
    label = LABEL_FONT.render('LEVEL', 1, UI_TEXT_COLOR)
    surface.blit(label, (start_x, 260))
    label = MAIN_FONT.render(f"{game.level}", 1, WHITE)
    surface.blit(label, (start_x, 285))

    # Time Played
    label = LABEL_FONT.render('PLAYED TIME', 1, UI_TEXT_COLOR)
    surface.blit(label, (start_x, 340))
    label = MAIN_FONT.render(f"{game.get_time_string()}", 1, WHITE)
    surface.blit(label, (start_x, 365))
    
    # Next Piece Header
    label = LABEL_FONT.render('NEXT', 1, UI_TEXT_COLOR)
    surface.blit(label, (start_x, 430))
    
    # Draw Next Piece
    next_shape = game.next_piece.shape[game.next_piece.rotation % len(game.next_piece.shape)]
    for i, line in enumerate(next_shape):
        row = list(line)
        for j, column in enumerate(row):
            if column == '0':
                # Center the next piece roughly
                nx = start_x + (j * BLOCK_SIZE)
                ny = 470 + (i * BLOCK_SIZE)
                pygame.draw.rect(surface, game.next_piece.color, (nx, ny, BLOCK_SIZE, BLOCK_SIZE), 0)

    pygame.display.update()

def main():
    locked_positions = {}
    game = Game()

    clock = pygame.time.Clock()
    
    change_piece = False
    run = True
    
    fall_time = 0

    while run:
        # Time management for falling piece
        game.update_grid(locked_positions)
        fall_speed = game.fall_speed_ms
        
        # Increment fall time based on CPU clock instead of fps directly to be smooth and frame independent
        dt = clock.tick(FPS)
        fall_time += dt
        
        game.update_time()

        if fall_time/1 >= fall_speed:
            fall_time = 0
            game.current_piece.y += 1
            if not (game.valid_space(game.current_piece, game.grid)) and game.current_piece.y > 0:
                game.current_piece.y -= 1
                change_piece = True

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.display.quit()
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    game.current_piece.x -= 1
                    if not game.valid_space(game.current_piece, game.grid):
                        game.current_piece.x += 1
                elif event.key == pygame.K_RIGHT:
                    game.current_piece.x += 1
                    if not game.valid_space(game.current_piece, game.grid):
                        game.current_piece.x -= 1
                elif event.key == pygame.K_UP:
                    game.current_piece.rotate(clockwise=True)
                    if not game.valid_space(game.current_piece, game.grid):
                        # Revert if not valid
                        game.current_piece.rotate(clockwise=False)
                elif event.key == pygame.K_DOWN:
                    game.current_piece.y += 1
                    # reset fall time when soft drop
                    fall_time = 0
                    if not game.valid_space(game.current_piece, game.grid):
                        game.current_piece.y -= 1
                        
                elif event.key == pygame.K_SPACE:
                    # Hard drop
                    while game.valid_space(game.current_piece, game.grid):
                        game.current_piece.y += 1
                    game.current_piece.y -= 1 # Step back outside
                    change_piece = True
                    fall_time = 0 # reset to immediately spawn next piece normally

        shape_pos = game.convert_shape_format(game.current_piece)

        # Place piece in grid if change_piece triggered
        if change_piece:
            for pos in shape_pos:
                p = (pos[0], pos[1])
                locked_positions[p] = game.current_piece.color
            
            game.current_piece = game.next_piece
            game.next_piece = game.get_new_piece()
            change_piece = False
            
            game.clear_rows(locked_positions)

        draw_window(WIN, game, locked_positions)

        if game.check_lost(locked_positions):
            run = False
            game.game_over = True
            game.save_highscore()

    draw_text_middle(WIN, "GAME OVER", 40, WHITE)
    pygame.display.update()
    pygame.time.delay(2000)

if __name__ == '__main__':
    main()

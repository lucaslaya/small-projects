import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT']='hide'
import pygame
import random

GRID_ROWS = 20
GRID_COLS = 20
CELL_SIZE = 40
MINE_COUNT = 40

WIDTH = GRID_COLS * CELL_SIZE
HEIGHT = GRID_ROWS * CELL_SIZE

game_state = "playing"

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()

# Create grid
grid = []
for row in range(GRID_ROWS):
    for col in range(GRID_COLS):
        cell = {
            'row': row,
            'col': col,
            'is_mine': False,
            'is_revealed': False,
            'is_flagged': False,
            'adjacent_mines': 0
        }
        grid.append(cell)

# Get cell by row and column
def get_cell(row, col):
    if 0 <= row < GRID_ROWS and 0 <= col < GRID_COLS:
        return grid[row * GRID_COLS + col]
    return None

# Randomly place mines on the grid
def place_mines():
    # Get random cells
    mine_cells = random.sample(grid, MINE_COUNT)

    # Set selected cells to mine
    for cell in mine_cells:
        cell['is_mine'] = True

def calculate_adjacent_mines():
    for cell in grid:
        if cell['is_mine']:
            continue

        row = cell['row']
        col = cell['col']
        mine_count = 0

        # Check neighbors
        for row_offset in [-1, 0, 1]:
            for col_offset in [-1, 0, 1]:
                # Skip current cell
                if row_offset == 0 and col_offset == 0:
                    continue

                neighbor = get_cell(row + row_offset, col + col_offset)
                if neighbor and neighbor['is_mine']:
                    mine_count += 1

        cell['adjacent_mines'] = mine_count

def draw_grid():
    for cell in grid:
        row = cell['row']
        col = cell['col']

        x = col * CELL_SIZE
        y = row * CELL_SIZE

        if cell['is_revealed']:
            color = (200, 200, 200) # Light gray for revealed
        else:
            color = (100, 100, 100) # Dark gray for unrevealed
        pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE))

        # Draw a cell border
        pygame.draw.rect(screen, (0, 0, 0), (x, y, CELL_SIZE, CELL_SIZE), 1)

        if cell['is_revealed']:
            if cell['is_mine']:
                # Draw mine - red circle
                center_x = x + CELL_SIZE // 2
                center_y = y + CELL_SIZE // 2
                pygame.draw.circle(screen, (255, 55, 55), (center_x, center_y), CELL_SIZE // 4)
            elif cell['adjacent_mines'] > 0:
                # Draw mine number
                font = pygame.font.Font(None, 36)
                text = font.render(str(cell['adjacent_mines']), True, (55, 55, 255))
                text_rect = text.get_rect(center=(x + CELL_SIZE // 2, y + CELL_SIZE // 2))
                screen.blit(text, text_rect)

        if cell['is_flagged']:
            center_x = x + CELL_SIZE // 2
            center_y = y + CELL_SIZE // 2
            pygame.draw.circle(screen, (255, 255, 55), (center_x, center_y), CELL_SIZE // 6)

def reveal_all_mines():
    for cell in grid:
        if cell['is_mine']:
            cell['is_revealed'] = True

# TODO: Max recursion reached when board is too big 
def check_win():
    for cell in grid:
        if not cell['is_mine'] and not cell['is_revealed']:
            return False

    return True

def reveal_cell(cell):
    global game_state

    if cell['is_revealed'] or cell['is_flagged']:
        return

    cell['is_revealed'] = True

    if cell['is_mine']:
        game_state = "lost"
        reveal_all_mines()
        return

    if check_win():
        game_state = "won"
        return

    # If no adjacent mines reveal neighbors
    if cell['adjacent_mines'] == 0:
        row = cell['row']
        col = cell['col']

        for row_offset in [-1, 0, 1]:
            for col_offset in [-1, 0, 1]:
                # Skip current cell
                if row_offset == 0 and col_offset == 0:
                    continue

                neighbor = get_cell(row + row_offset, col + col_offset)
                if neighbor and not neighbor['is_mine']:
                    reveal_cell(neighbor)

def flag_cell(cell):
    if cell['is_revealed']:
        return

    cell['is_flagged'] = not cell['is_flagged']

# TODO: Place mines usually ran after first click to prevent instant loss 
place_mines()
calculate_adjacent_mines()
running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_state != "playing":
                continue

            mouse_x, mouse_y = pygame.mouse.get_pos()
            clicked_col = mouse_x // CELL_SIZE
            clicked_row = mouse_y // CELL_SIZE
            clicked_cell = get_cell(clicked_row, clicked_col)

            if clicked_cell:
                if event.button == 1:   # Left click
                    reveal_cell(clicked_cell)
                elif event.button == 3:
                    flag_cell(clicked_cell)

    screen.fill('black')
    draw_grid()

    if game_state == "won":
        font = pygame.font.Font(None, 80)
        text = font.render("You Win!", True, (55, 255, 55))
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, text_rect)

    if game_state == "lost":
        font = pygame.font.Font(None, 80)
        text = font.render("Game Over!", True, (55, 255, 55))
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, text_rect)

    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()

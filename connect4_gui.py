import sys
import math
import random
import pygame

# ---------------------------------------------------------
# GAME CONFIGURATION
# ---------------------------------------------------------
ROW_COUNT = 6
COLUMN_COUNT = 7

PLAYER_PIECE = 'X'
AI_PIECE = 'O'
EMPTY = '-'
WINDOW_LENGTH = 4

# GUI settings
SQ = 100                      # size of one cell in pixels
RADIUS = SQ // 2 - 5
WIDTH = COLUMN_COUNT * SQ
HEIGHT = (ROW_COUNT + 1) * SQ  # extra top row for the hovering piece

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (30, 60, 200)
LIGHT_BLUE = (70, 110, 240)
RED = (220, 40, 40)
YELLOW = (240, 200, 30)

# ---------------------------------------------------------
# GAME LOGIC (same as the terminal version)
# ---------------------------------------------------------


def create_board():
    return [[EMPTY for _ in range(COLUMN_COUNT)] for _ in range(ROW_COUNT)]


def drop_piece(board, row, col, piece):
    board[row][col] = piece


def is_valid_location(board, col):
    return board[ROW_COUNT - 1][col] == EMPTY


def get_next_open_row(board, col):
    for r in range(ROW_COUNT):
        if board[r][col] == EMPTY:
            return r


def get_valid_locations(board):
    return [c for c in range(COLUMN_COUNT) if is_valid_location(board, c)]


def winning_move(board, piece):
    # Horizontal
    for c in range(COLUMN_COUNT - 3):
        for r in range(ROW_COUNT):
            if board[r][c] == piece and board[r][c+1] == piece and board[r][c+2] == piece and board[r][c+3] == piece:
                return True
    # Vertical
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT - 3):
            if board[r][c] == piece and board[r+1][c] == piece and board[r+2][c] == piece and board[r+3][c] == piece:
                return True
    # Positive diagonal
    for c in range(COLUMN_COUNT - 3):
        for r in range(ROW_COUNT - 3):
            if board[r][c] == piece and board[r+1][c+1] == piece and board[r+2][c+2] == piece and board[r+3][c+3] == piece:
                return True
    # Negative diagonal
    for c in range(COLUMN_COUNT - 3):
        for r in range(3, ROW_COUNT):
            if board[r][c] == piece and board[r-1][c+1] == piece and board[r-2][c+2] == piece and board[r-3][c+3] == piece:
                return True
    return False


def is_terminal_node(board):
    return winning_move(board, PLAYER_PIECE) or winning_move(board, AI_PIECE) or len(get_valid_locations(board)) == 0


def evaluate_window(window, piece):
    score = 0
    opp_piece = AI_PIECE if piece == PLAYER_PIECE else PLAYER_PIECE

    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count(EMPTY) == 1:
        score += 5
    elif window.count(piece) == 2 and window.count(EMPTY) == 2:
        score += 2

    if window.count(opp_piece) == 3 and window.count(EMPTY) == 1:
        score -= 8

    return score


def score_position(board, piece):
    score = 0

    center_array = [row[COLUMN_COUNT // 2] for row in board]
    score += center_array.count(piece) * 3

    for r in range(ROW_COUNT):
        for c in range(COLUMN_COUNT - 3):
            score += evaluate_window(board[r][c:c+WINDOW_LENGTH], piece)

    for c in range(COLUMN_COUNT):
        col_array = [row[c] for row in board]
        for r in range(ROW_COUNT - 3):
            score += evaluate_window(col_array[r:r+WINDOW_LENGTH], piece)

    for r in range(ROW_COUNT - 3):
        for c in range(COLUMN_COUNT - 3):
            score += evaluate_window([board[r+i][c+i] for i in range(WINDOW_LENGTH)], piece)

    for r in range(ROW_COUNT - 3):
        for c in range(COLUMN_COUNT - 3):
            score += evaluate_window([board[r+3-i][c+i] for i in range(WINDOW_LENGTH)], piece)

    return score


def minimax(board, depth, maximizingPlayer):
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)

    if depth == 0 or is_terminal:
        if is_terminal:
            if winning_move(board, AI_PIECE):
                return (None, 100000000000000)
            elif winning_move(board, PLAYER_PIECE):
                return (None, -10000000000000)
            else:
                return (None, 0)
        else:
            return (None, score_position(board, AI_PIECE))

    if maximizingPlayer:
        value = -math.inf
        column = random.choice(valid_locations)
        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = [r[:] for r in board]
            drop_piece(b_copy, row, col, AI_PIECE)
            new_score = minimax(b_copy, depth - 1, False)[1]
            if new_score > value:
                value = new_score
                column = col
        return column, value
    else:
        value = math.inf
        column = random.choice(valid_locations)
        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = [r[:] for r in board]
            drop_piece(b_copy, row, col, PLAYER_PIECE)
            new_score = minimax(b_copy, depth - 1, True)[1]
            if new_score < value:
                value = new_score
                column = col
        return column, value

# ---------------------------------------------------------
# GUI
# ---------------------------------------------------------


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Connect 4 AI")

title_font = pygame.font.SysFont("arial", 80, bold=True)
font = pygame.font.SysFont("arial", 40, bold=True)
small_font = pygame.font.SysFont("arial", 26)


def draw_text(text, f, color, center):
    img = f.render(text, True, color)
    screen.blit(img, img.get_rect(center=center))


def draw_board(board):
    screen.fill(BLACK)
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT):
            x = c * SQ
            y = (ROW_COUNT - r) * SQ   # row 0 is drawn at the bottom
            pygame.draw.rect(screen, BLUE, (x, y, SQ, SQ))
            color = BLACK
            if board[r][c] == PLAYER_PIECE:
                color = RED
            elif board[r][c] == AI_PIECE:
                color = YELLOW
            pygame.draw.circle(screen, color, (x + SQ // 2, y + SQ // 2), RADIUS)


def menu():
    buttons = [("Easy", 2), ("Medium", 4), ("Hard", 5)]
    rects = [pygame.Rect((WIDTH - 300) // 2, 250 + i * 100, 300, 70) for i in range(3)]

    while True:
        screen.fill(BLACK)
        draw_text("CONNECT 4", title_font, YELLOW, (WIDTH // 2, 120))
        draw_text("Choose difficulty", small_font, WHITE, (WIDTH // 2, 200))

        mouse = pygame.mouse.get_pos()
        for (label, depth), rect in zip(buttons, rects):
            color = LIGHT_BLUE if rect.collidepoint(mouse) else BLUE
            pygame.draw.rect(screen, color, rect, border_radius=12)
            draw_text(label, font, WHITE, rect.center)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for (label, depth), rect in zip(buttons, rects):
                    if rect.collidepoint(event.pos):
                        return depth

        pygame.display.update()


def result_after(piece, board):
    if winning_move(board, piece):
        return "You win!" if piece == PLAYER_PIECE else "AI wins!"
    if len(get_valid_locations(board)) == 0:
        return "It's a draw!"
    return None


def play(depth):
    board = create_board()
    message = None
    turn = random.randint(0, 1)   # 0 = human, 1 = AI

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if message is not None:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    return        # go back to the menu
                continue

            if event.type == pygame.MOUSEBUTTONDOWN and turn == 0:
                col = event.pos[0] // SQ
                if 0 <= col < COLUMN_COUNT and is_valid_location(board, col):
                    row = get_next_open_row(board, col)
                    drop_piece(board, row, col, PLAYER_PIECE)
                    message = result_after(PLAYER_PIECE, board)
                    turn = 1

        # --- Drawing ---
        draw_board(board)
        if message is not None:
            draw_text(message, font, WHITE, (WIDTH // 2, 35))
            draw_text("Click to continue", small_font, WHITE, (WIDTH // 2, 75))
        elif turn == 0:
            x = min(max(pygame.mouse.get_pos()[0], RADIUS), WIDTH - RADIUS)
            pygame.draw.circle(screen, RED, (x, SQ // 2), RADIUS)
        else:
            draw_text("AI is thinking...", font, WHITE, (WIDTH // 2, SQ // 2))
        pygame.display.update()

        # --- AI move (runs after the screen is drawn) ---
        if message is None and turn == 1:
            col, _ = minimax(board, depth, True)
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, AI_PIECE)
            message = result_after(AI_PIECE, board)
            turn = 0
            pygame.event.clear()   # ignore clicks made while the AI was thinking


def main():
    while True:
        depth = menu()
        play(depth)


if __name__ == "__main__":
    main()
import pygame
import sys

def tic_tac_toe():
    # Initialize Pygame
    pygame.init()

    # Constants
    WIDTH, HEIGHT = 250, 250
    LINE_WIDTH = 5
    BOARD_ROWS, BOARD_COLS = 3, 3
    SQUARE_SIZE = WIDTH // BOARD_COLS
    CIRCLE_RADIUS = SQUARE_SIZE // 4.5
    CROSS_WIDTH = SQUARE_SIZE // 10
    BG_COLOR = (0, 0, 0)
    BLUE = (0, 0, 255)
    RED = (255, 0, 0)
    LINE_COLOR = (128, 128, 128)
    OFFSET_X, OFFSET_Y = 50, 50  # Offset values to move the board

    # Load click sound
    click_sound = pygame.mixer.Sound('click.mp3')

    # Create the game window
    screen = pygame.display.set_mode((350, 350))
    pygame.display.set_caption("Tic Tac Toe")

    # Initialize the board
    board = [['' for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]

    def draw_board():
        screen.fill(BG_COLOR)
        for row in range(1, BOARD_ROWS):
            pygame.draw.line(screen, LINE_COLOR, (OFFSET_X, row * SQUARE_SIZE + OFFSET_Y), (WIDTH + OFFSET_X, row * SQUARE_SIZE + OFFSET_Y), LINE_WIDTH)
        for col in range(1, BOARD_COLS):
            pygame.draw.line(screen, LINE_COLOR, (col * SQUARE_SIZE + OFFSET_X, OFFSET_Y), (col * SQUARE_SIZE + OFFSET_X, HEIGHT + OFFSET_Y), LINE_WIDTH)

    def draw_symbols():
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if board[row][col] == 'O':
                    pygame.draw.circle(screen, BLUE, (col * SQUARE_SIZE + SQUARE_SIZE // 2 + OFFSET_X, row * SQUARE_SIZE + SQUARE_SIZE // 2 + OFFSET_Y), CIRCLE_RADIUS, 6)
                elif board[row][col] == 'X':
                    pygame.draw.line(screen, RED, (col * SQUARE_SIZE + CROSS_WIDTH + 20 + OFFSET_X, row * SQUARE_SIZE + CROSS_WIDTH + 20 + OFFSET_Y), 
                                                    (col * SQUARE_SIZE + SQUARE_SIZE - CROSS_WIDTH - 20 + OFFSET_X, row * SQUARE_SIZE + SQUARE_SIZE - CROSS_WIDTH - 20 + OFFSET_Y), CROSS_WIDTH)
                    pygame.draw.line(screen, RED, (col * SQUARE_SIZE + CROSS_WIDTH + 20 + OFFSET_X, row * SQUARE_SIZE + SQUARE_SIZE - CROSS_WIDTH - 20 + OFFSET_Y), 
                                                    (col * SQUARE_SIZE + SQUARE_SIZE - CROSS_WIDTH - 20 + OFFSET_X, row * SQUARE_SIZE + CROSS_WIDTH + 20 + OFFSET_Y), CROSS_WIDTH)

    def check_winner():
        # Check rows
        for row in range(BOARD_ROWS):
            if board[row][0] == board[row][1] == board[row][2] != '':
                return board[row][0]
        # Check columns
        for col in range(BOARD_COLS):
            if board[0][col] == board[1][col] == board[2][col] != '':
                return board[0][col]
        # Check diagonals
        if board[0][0] == board[1][1] == board[2][2] != '':
            return board[0][0]
        if board[0][2] == board[1][1] == board[2][0] != '':
            return board[0][2]
        return None

    def is_board_full():
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if board[row][col] == '':
                    return False
        return True

    def draw_winner(winner):
        font = pygame.font.SysFont(None, 30)
        if winner == 'X':
            text = font.render("Player 1 wins!!", True, RED)
        elif winner == 'O':
            text = font.render("Player 2 wins!!", True, BLUE)
        else:
            text = font.render(f"{winner}", True, LINE_COLOR)
        screen.blit(text, (110 , 10))
        pygame.display.update()
        pygame.time.delay(3000)

    def restart_game():
        nonlocal board, turn, game_over
        board = [['' for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
        turn = 'X'
        game_over = False
        draw_board()
        draw_symbols()

    def draw_start_screen():
        screen.fill(BG_COLOR)
        font = pygame.font.SysFont(None, 40)
        title = font.render("Tic Tac Toe", True, (255, 255, 255))
        screen.blit(title, (110, 50))

        font = pygame.font.SysFont(None, 30)
        rules = [
            "Rules:",
            "1. Player 1 is X",
            "2. Player 2 is O",
            "3. Take turns to place symbols",
            "4. First to get 3 in a row wins"
        ]
        y_offset = 100
        for rule in rules:
            text = font.render(rule, True, (255, 255, 255))
            screen.blit(text, (30, y_offset))
            y_offset += 30

        # Draw "Start" button
        pygame.draw.rect(screen, (255, 255, 255), (65, 250, 100, 50))
        text = font.render("Start", True, BG_COLOR)
        screen.blit(text, (90, 260))

        # Draw "Exit" button next to "Start" button
        pygame.draw.rect(screen, (255, 255, 255), (185, 250, 100, 50))
        text = font.render("Exit", True, BG_COLOR)
        screen.blit(text, (210, 260))

    def check_start_click(pos):
        x, y = pos
        if 65 <= x <= 165 and 250 <= y <= 300:
            return True
        return False

    def check_exit_click(pos):
        x, y = pos
        if 185 <= x <= 285 and 250 <= y <= 300:
            return True
        return False

    # Main game loop
    turn = 'X'
    game_over = False
    start_game = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if start_game:
                if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                    mouseX = event.pos[0] - OFFSET_X
                    mouseY = event.pos[1] - OFFSET_Y

                    if 0 <= mouseX < WIDTH and 0 <= mouseY < HEIGHT:
                        clicked_row = mouseY // SQUARE_SIZE
                        clicked_col = mouseX // SQUARE_SIZE

                        if board[clicked_row][clicked_col] == '':
                            click_sound.play()  # Play click sound
                            board[clicked_row][clicked_col] = turn
                            turn = 'O' if turn == 'X' else 'X'

                draw_board()
                draw_symbols()

                winner = check_winner()
                if winner:
                    draw_winner(winner)
                    game_over = True

                if is_board_full() and not winner:
                    draw_winner("It's a tie!")
                    game_over = True
            else:
                draw_start_screen()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if check_start_click(event.pos):
                        pygame.mixer.music.stop()
                        start_game = True
                        draw_board()
                    elif check_exit_click(event.pos):
                        return   # Return to dashboard function

        pygame.display.update()

        if game_over:
            return 1 if winner == 'X' else 2 if winner == 'O' else 0  # Return from tic_tac_toe() function to main loop
    # No need to call pygame.quit() or sys.exit() here

def dashboard():
    return
    # Add dashboard logic here

if __name__ == "__main__":
    dashboard()

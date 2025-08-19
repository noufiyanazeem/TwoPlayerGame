import pygame
import sys
import numpy as np

def connect4Game():
    # Initialize pygame
    pygame.init()

    # Constants
    ROW_COUNT = 6
    COLUMN_COUNT = 7
    SQUARESIZE = 50
    RADIUS = int(SQUARESIZE / 2 - 5)
    width = COLUMN_COUNT * SQUARESIZE
    height = (ROW_COUNT + 1) * SQUARESIZE
    size = (width, height)
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    YELLOW = (255, 255, 0)

    # Create the game board
    def create_board():
        board = np.zeros((ROW_COUNT, COLUMN_COUNT))
        return board

    def print_board(board):
        print(np.flip(board, 0))

    # Drop a piece into the board
    def drop_piece(board, row, col, piece):
        board[row][col] = piece

    # Check if a move is valid
    def is_valid_location(board, col):
        return board[ROW_COUNT - 1][col] == 0

    # Get the next open row in a column
    def get_next_open_row(board, col):
        for r in range(ROW_COUNT):
            if board[r][col] == 0:
                return r

    def draw_board(board):
        for c in range(COLUMN_COUNT):
            for r in range(ROW_COUNT):
                pygame.draw.rect(screen, (128, 128, 128), (c * SQUARESIZE, r * SQUARESIZE + SQUARESIZE, SQUARESIZE, SQUARESIZE))
                if board[r][c] == 0:
                    pygame.draw.circle(screen, BLACK, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)
                elif board[r][c] == 1:
                    pygame.draw.circle(screen, RED, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)
                else:
                    pygame.draw.circle(screen, BLUE, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)
        pygame.display.update()

    # Check for a win
    def winning_move(board, piece):
        # Check horizontal locations
        for c in range(COLUMN_COUNT - 3):
            for r in range(ROW_COUNT):
                if board[r][c] == piece and board[r][c + 1] == piece and board[r][c + 2] == piece and board[r][c + 3] == piece:
                    return True

        # Check vertical locations
        for c in range(COLUMN_COUNT):
            for r in range(ROW_COUNT - 3):
                if board[r][c] == piece and board[r + 1][c] == piece and board[r + 2][c] == piece and board[r + 3][c] == piece:
                    return True

        # Check positively sloped diagonals
        for c in range(COLUMN_COUNT - 3):
            for r in range(ROW_COUNT - 3):
                if board[r][c] == piece and board[r + 1][c + 1] == piece and board[r + 2][c + 2] == piece and board[r + 3][c + 3] == piece:
                    return True

        # Check negatively sloped diagonals
        for c in range(COLUMN_COUNT - 3):
            for r in range(3, ROW_COUNT):
                if board[r][c] == piece and board[r - 1][c + 1] == piece and board[r - 2][c + 2] == piece and board[r - 3][c + 3] == piece:
                    return True

    # Initialize the game board
    board = create_board()

    # Set up the Pygame window
    screen = pygame.display.set_mode(size)
    pygame.display.set_caption("Connect Four")
    myfont = pygame.font.SysFont(None, 30)

    draw_board(board)
    pygame.display.update()

    # Load click sound
    click_sound = pygame.mixer.Sound('click.mp3')

    def is_board_full(board):
        return np.all(board != 0)

    def reset_game():
        screen.fill(BLACK)
        pygame.display.update()
        board[:] = 0
        draw_board(board)

    def draw_start_screen():
        screen.fill(BLACK)
        font = pygame.font.SysFont(None, 40)
        title = font.render("Connect Four", True, (255, 255, 255))
        screen.blit(title, (90, 50))

        font = pygame.font.SysFont(None, 30)
        rules = [
            "Rules:",
            "1. Player 1 is RED",
            "2. Player 2 is BLUE",
            "3. Take turns to drop discs",
            "4. First to connect 4 wins"
        ]
        y_offset = 100
        for rule in rules:
            text = font.render(rule, True, (255, 255, 255))
            screen.blit(text, (30, y_offset))
            y_offset += 30

        pygame.draw.rect(screen, (255, 255, 255), (65, 250, 100, 50))
        text = font.render("Start", True, BLACK)
        screen.blit(text, (90, 260))

        # Draw "Exit" button next to "Start" button
        pygame.draw.rect(screen, (255, 255, 255), (185, 250, 100, 50))
        text = font.render("Exit", True, BLACK)
        screen.blit(text, (210, 260))

        pygame.display.update()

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
    turn = 0
    game_over = False
    start_game = False

    while not game_over:
        if not start_game:
            draw_start_screen()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            if start_game:
                if event.type == pygame.MOUSEMOTION:
                    pygame.draw.rect(screen, BLACK, (0, 0, width, SQUARESIZE))
                    posx = event.pos[0]
                    if turn == 0:
                        pygame.draw.circle(screen, RED, (posx, int(SQUARESIZE / 2)), RADIUS)
                    else:
                        pygame.draw.circle(screen, BLUE, (posx, int(SQUARESIZE / 2)), RADIUS)
                    pygame.display.update()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    click_sound.play()  # Play click sound
                    pygame.draw.rect(screen, BLACK, (0, 0, width, SQUARESIZE))
                    # Ask for Player 1 Input
                    if turn == 0:
                        posx = event.pos[0]
                        col = int(np.floor(posx / SQUARESIZE))

                        if is_valid_location(board, col):
                            row = get_next_open_row(board, col)
                            drop_piece(board, row, col, 1)

                            if winning_move(board, 1):
                                label = myfont.render("Player 1 wins!!", 1, RED)
                                screen.blit(label, (110, 10))
                                game_over = True

                    # Ask for Player 2 Input
                    else:
                        posx = event.pos[0]
                        col = int(np.floor(posx / SQUARESIZE))

                        if is_valid_location(board, col):
                            row = get_next_open_row(board, col)
                            drop_piece(board, row, col, 2)

                            if winning_move(board, 2):
                                label = myfont.render("Player 2 wins!!", 1, BLUE)
                                screen.blit(label, (110, 10))
                                game_over = True

                    if is_board_full(board):
                        label = myfont.render("Game Over! Board is full.", 1, (255, 255, 255))
                        screen.blit(label, (50, 10))
                        pygame.display.update()
                        pygame.time.wait(3000)
                        game_over = True

                    draw_board(board)

                    turn += 1
                    turn = turn % 2

                    if game_over:
                        pygame.time.wait(3000)
                        break
            else:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if check_start_click(event.pos):
                        pygame.mixer.music.stop()  # Stop background track
                        start_game = True
                        draw_board(board)
                    elif check_exit_click(event.pos):
                        pygame.mixer.music.stop()  # Stop background track
                        return
                        #return dashboard()  # Return to dashboard function

        pygame.display.update()

    if game_over:
        return 1 if winning_move(board, 1) else 2 if winning_move(board, 2) else 0  # Return from connect4Game() function to main loop

    pygame.quit()

# def dashboard():
#     return 1 if winning_move(board, 1) else 2 if winning_move(board, 2) else 0

# Run the game
# connect4Game()

    
    # Return the winner after the game ends
    # if game_over:
    #     if is_board_full(board) and not winning_move(board, 1) and not winning_move(board, 2):
    #         return 0  # Draw
    #     return 1 if winning_move(board, 1) else 2 if winning_move(board, 2) else 0

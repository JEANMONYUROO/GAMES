EMPTY = '.'
BLACK = 'b'
WHITE = 'w'

def create_board():
    board = []
    for row in range(8):
        board_row = []
        for col in range(8):
            if (row + col) % 2 == 1:
                if row < 3:
                    board_row.append(WHITE)
                elif row > 4:
                    board_row.append(BLACK)
                else:
                    board_row.append(EMPTY)
            else:
                board_row.append(EMPTY)
        board.append(board_row)
    return board

def print_board(board):
    BLUE_BG = '\033[44m'
    WHITE_BG = '\033[47m'
    RESET = '\033[0m'
    print('  ' + ' '.join(str(i) for i in range(8)))
    for idx, row in enumerate(board):
        line = f"{idx} "
        for col, cell in enumerate(row):
            bg = BLUE_BG if (idx + col) % 2 == 1 else WHITE_BG
            piece = cell if cell != EMPTY else ' '
            line += f"{bg}{piece}{RESET} "
        print(line)

def valid_move(board, player, src, dst):
    sr, sc = src
    dr, dc = dst
    if not (0 <= dr < 8 and 0 <= dc < 8):
        return False
    if board[sr][sc] != player or board[dr][dc] != EMPTY:
        return False
    direction = 1 if player == BLACK else -1
    # Simple move
    if dr == sr + direction and abs(dc - sc) == 1:
        return True
    # Capture move
    if dr == sr + 2 * direction and abs(dc - sc) == 2:
        mid_r, mid_c = sr + direction, sc + (dc - sc) // 2
        if board[mid_r][mid_c] != EMPTY and board[mid_r][mid_c] != player:
            return True
    return False

def make_move(board, player, src, dst):
    sr, sc = src
    dr, dc = dst
    board[dr][dc] = player
    board[sr][sc] = EMPTY
    # Handle capture
    if abs(dr - sr) == 2:
        mid_r, mid_c = (sr + dr) // 2, (sc + dc) // 2
        board[mid_r][mid_c] = EMPTY

def has_moves(board, player):
    direction = 1 if player == BLACK else -1
    for r in range(8):
        for c in range(8):
            if board[r][c] == player:
                for dc in [-1, 1]:
                    # Simple move
                    nr, nc = r + direction, c + dc
                    if 0 <= nr < 8 and 0 <= nc < 8 and board[nr][nc] == EMPTY:
                        return True
                    # Capture move
                    nr2, nc2 = r + 2 * direction, c + 2 * dc
                    mid_r, mid_c = r + direction, c + dc
                    if (0 <= nr2 < 8 and 0 <= nc2 < 8 and
                        board[nr2][nc2] == EMPTY and
                        board[mid_r][mid_c] != EMPTY and
                        board[mid_r][mid_c] != player):
                        return True
    return False

def main():
    board = create_board()
    player = BLACK
    while True:
        print_board(board)
        if not has_moves(board, player):
            print(f"{'Black' if player == BLACK else 'White'} has no moves. Game over!")
            break
        print(f"{'Black' if player == BLACK else 'White'}'s turn.")
        try:
            src = tuple(map(int, input("Enter source row,col: ").split(',')))
            dst = tuple(map(int, input("Enter dest row,col: ").split(',')))
        except Exception:
            print("Invalid input. Try again.")
            continue
        if valid_move(board, player, src, dst):
            make_move(board, player, src, dst)
            player = WHITE if player == BLACK else BLACK
        else:
            print("Invalid move. Try again.")

if __name__ == "__main__":
    main()
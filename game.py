class GameLogic:
    def __init__(self):
        # Set up the game board
        self.init_board()

    def init_board(self):
        # Make a new empty board
        self.board = [[None for _ in range(3)] for _ in range(3)]

    def place_move(self, row, col, player):
        # Put a move on the board if possible
        if 0 <= row < 3 and 0 <= col < 3 and self.board[row][col] is None:
            self.board[row][col] = player
            return True
        return False

    def check_win(self):
        # Check if someone has won
        b = self.board
        for i in range(3):
            if b[i][0] == b[i][1] == b[i][2] and b[i][0] is not None:
                return b[i][0]
            if b[0][i] == b[1][i] == b[2][i] and b[0][i] is not None:
                return b[0][i]
        if b[0][0] == b[1][1] == b[2][2] and b[0][0] is not None:
            return b[0][0]
        if b[0][2] == b[1][1] == b[2][0] and b[0][2] is not None:
            return b[0][2]
        return None

    def check_draw(self):
        # Check if the game is a draw
        if self.check_win() is not None:
            return False
        for row in self.board:
            if None in row:
                return False
        return True

    def restart_board(self):
        # Reset the board to empty
        self.init_board()
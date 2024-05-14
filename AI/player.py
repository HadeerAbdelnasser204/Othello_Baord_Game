from copy import deepcopy


class Player:
    def __init__(self, color):
        self.coins = 30
        self.color = color

    def use_coin(self):
        if self.coins > 0:
            self.coins -= 1
        return self.coins > 0  # Return False when coins run out


class HumanPlayer(Player):
    def __init__(self, color):
        super().__init__(color)


class ComputerPlayer(Player):
    def __init__(self, color):
        super().__init__(color)

    def make_move(self, board, depth):
        value, move = self.alpha_beta_search(board, -10000000000, 1000000000, depth, True)
        return move[0], move[1]

    def alpha_beta_search(self, board, alpha, beta, depth, maximizing_player):
        if depth == 0 or board.game_over() != 'N':
            return self.utility(board), []

        valid_moves = board.get_all_valid_moves(self.color)
        if not valid_moves:
            board_copy = deepcopy(board)
            if maximizing_player:
                value, move = self.alpha_beta_search(board_copy, alpha, beta, depth - 1, False)
                return value, move
            else:
                value, move = self.alpha_beta_search(board_copy, alpha, beta, depth - 1, True)
                return value, move

        if maximizing_player:
            max_value = -10000000000
            best_move = []
            for cur_move in valid_moves:
                board_copy = deepcopy(board)
                new_board = board_copy.update_board(cur_move[0], cur_move[1], self.color)
                value, move = self.alpha_beta_search(new_board, alpha, beta, depth - 1, False)
                if value > max_value:
                    max_value = value
                    best_move = cur_move
                alpha = max(alpha, value)
                if beta <= alpha:
                    break
            return max_value, best_move

        else:
            min_value = 10000000000
            best_move = []
            for cur_move in valid_moves:
                board_copy = deepcopy(board)
                new_board = board_copy.update_board(cur_move[0], cur_move[1], 'W' if self.color == 'B' else 'B')
                value, move = self.alpha_beta_search(new_board, alpha, beta, depth - 1, True)
                if value < min_value:
                    min_value = value
                    best_move = cur_move
                beta = min(alpha, value)
                if beta <= alpha:
                    break
            return min_value, best_move

    def utility(self, board):  # alpha beta evaluation function
        white = 0
        black = 0
        for r in range(8):
            for c in range(8):
                if board.board[r][c] == 'W':
                    white += 1
                elif board.board[r][c] == 'B':
                    black += 1
        if self.color == "W":
            return white - black
        return black - white

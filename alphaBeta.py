from player import Player
from controller import Controller


def alpha_beta_pruning(board, depth, alpha, beta, maximizing_player):
     
     if depth == 0 or board.gameOver(board,Player.player1, Player.player2):
        return evaluate_board(board), None  # Return the evaluation score and move

     if maximizing_player:
        max_score = float('-inf')
        best_move = None
        for move in Controller.getMove(board,maximizing_player):  # Assuming 'B' represents the maximizing player
            new_board = board.updateBoard(board, move, 'B')
            score, _ = alpha_beta_pruning(new_board, depth - 1, alpha, beta, False)
            if score > max_score:
                 max_score = score
                 best_move = move
                 alpha = max(alpha, max_score)
            if beta <= alpha:
                break  # Beta cut-off
                return max_score, best_move
            else: 
                min_score = float('inf')
                best_move = None
                for move in get_valid_moves(board, 'W'):  # Assuming 'W' represents the minimizing player
                    new_board = make_move(board, move, 'W')
                    score, _ = alpha_beta_pruning(new_board, depth - 1, alpha, beta, True)
                    if score < min_score:
                        min_score = score
                        best_move = move
                    beta = min(beta, min_score)
                    if beta <= alpha:
                        break  # Alpha cut-off
                return min_score, best_move
    




                            

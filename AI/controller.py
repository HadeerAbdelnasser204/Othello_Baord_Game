from player import ComputerPlayer, HumanPlayer

from board import Board

class Controller:
    def __init__(self):
        self.board = Board()  
        self.player1 = None
        self.player2 = None

    def run(self):
        print("Welcome to Othello Game!")
        color = input("Choose your color: White (W) or Black (B): ").upper()
        while color not in ['W', 'B']:
            print("Invalid choice! Please choose either 'W' for White or 'B' for Black.")
            color = input("Choose your color: White (W) or Black (B): ").upper()

        difficulty = input("Choose difficulty level: Easy (E), Medium (M), or Hard (H): ").upper()
        while difficulty not in ['E', 'M', 'H']:
            print("Invalid choice! Please choose either 'E' for Easy, 'M' for Medium, or 'H' for Hard.")
            difficulty = input("Choose difficulty level: Easy (E), Medium (M), or Hard (H): ").upper()

        if color == 'W':
            self.player1 = HumanPlayer('W')
            self.player2 = ComputerPlayer('B')
        else:
            self.player1 = HumanPlayer('B')
            self.player2 = ComputerPlayer('W')

        current_player = self.player1  # Default to Player 1 starting
        skip = 0  # Variable to count consecutive skips due to no valid moves

        while True:
            print(f"\nIt's {current_player.color}'s turn. Remaining coins: {current_player.coins}")
            valid_moves = self.board.get_all_valid_moves(current_player.color)
            self.board.display_board(valid_moves)
            print(valid_moves)


            if self.board.game_over() == 'F':
                print("Board is full. Game over.")
                break

            if not valid_moves:
                print("No valid moves available.")
                if skip == 1:  # This means two consecutive turns had no valid moves
                    print("Two consecutive turns with no valid moves. Game over.")
                    break
                skip += 1  # Increment the skip counter because current player has no valid moves
                current_player = self.player2 if current_player == self.player1 else self.player1
                continue
            else:
                skip = 0  # Reset skip counter because there are valid moves

            if isinstance(current_player, HumanPlayer):
                row, column = self.get_human_move(valid_moves)
            else:
                row, column = current_player.make_move(self.board, self.get_depth(difficulty))

            self.board.update_board(row, column, current_player.color)
            if not current_player.use_coin():
                print(f"{current_player.color} has run out of coins. Game over.")
                break

            current_player = self.player2 if current_player == self.player1 else self.player1

        self.board.display_board()
        self.announce_winner()

    def get_human_move(self, valid_moves):
        row = int(input("Enter the desired row between 0 and 7: "))
        column = int(input("Enter the desired column between 0 and 7: "))
        while [row, column] not in valid_moves:
            print("INVALID MOVE! Try again.")
            row = int(input("Enter the desired row between 0 and 7: "))
            column = int(input("Enter the desired column between 0 and 7: "))
        return row, column

    def announce_winner(self):
        white = black = 0
        for i in range(8):
            for j in range(8):
                if self.board.board[i][j] == 'W':
                    white += 1
                elif self.board.board[i][j] == 'B':
                    black += 1

        if self.player1.color == 'W':
            white_player = "Player 1"
            black_player = "Player 2"
        else:
            white_player = "Player 2"
            black_player = "Player 1"

        if white > black:
            print(f"White wins! Congratulations {white_player}")
        elif black > white:
            print(f"Black wins! Congratulations {black_player}")
        else:
            print("It's a draw!")

    @staticmethod
    def get_depth(difficulty):
        if difficulty == 'E':
            return 1
        elif difficulty == 'M':
            return 3
        elif difficulty == 'H':
            return 5

    

    @staticmethod
    def get_depth(difficulty):
        if difficulty == 'E':
            return 1
        elif difficulty == 'M':
            return 3
        elif difficulty == 'H':
            return 5

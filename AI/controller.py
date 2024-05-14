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
            current_player = self.player2
        else:
            self.player1 = HumanPlayer('B')
            self.player2 = ComputerPlayer('W')
            current_player = self.player1

        skip = 0
        while self.board.game_over() == 'N':
            self.board.display_board()
            print(f"It's {current_player.color}'s turn.")
            valid_moves = self.board.get_all_valid_moves(current_player.color)

            if not valid_moves and skip == 2:
                break
            elif not valid_moves:
                current_player = self.player2 if current_player == self.player1 else self.player1
                skip += 1
                continue
            elif valid_moves:
                skip = 0

            if isinstance(current_player, HumanPlayer):
                print("YOUR MOVES: ", valid_moves)
                row = int(input("Enter the desired row between 0 and 7: "))
                column = int(input("Enter the desired column between 0 and 7: "))

                while [row, column] not in valid_moves:
                    print("INVALID MOVE !")
                    row = int(input("Enter the desired row between 0 and 7: "))
                    column = int(input("Enter the desired column between 0 and 7: "))
            else:
                row, column = current_player.make_move(self.board, self.get_depth(difficulty))

            self.board.update_board(row, column, current_player.color)
            current_player = self.player2 if current_player == self.player1 else self.player1

        self.board.display_board()
        if self.board.game_over() == 'W':
            if color == 'W':
                print(f"PLAYER 1 WITH COLOR {self.player1.color} WINS !")
            else:
                print(f"PLAYER 2 WITH COLOR {self.player2.color} WINS !")
        elif self.board.game_over() == 'B':
            if color == 'W':
                print(f"PLAYER 2 WITH COLOR {self.player2.color} WINS !")
            else:
                print(f"PLAYER 1 WITH COLOR {self.player1.color} WINS !")
        else:
            print("DRAW")

    @staticmethod
    def get_depth(difficulty):
        if difficulty == 'E':
            return 1
        elif difficulty == 'M':
            return 3
        elif difficulty == 'H':
            return 5

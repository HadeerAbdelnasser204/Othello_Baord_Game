
class Board:
    def __init__(self):
        self.board = [["o"] * 8 for _ in range(8)]
        self.board[3][3] = "W"
        self.board[3][4] = "B"
        self.board[4][4] = "W"
        self.board[4][3] = "B"

    def update_board(self, row, column, color):
        # updating logic
        if self.board[row][column] == "o":
            self.board[row][column] = color

            # checking down cells
            for i in range(row + 1, 8):
                if self.board[i][column] == color:
                    update = True
                    for j in range(row + 1, i):
                        if self.board[j][column] == "o":
                            update = False
                            break

                    if update:
                        for j in range(row + 1, i):
                            if self.board[j][column] != color and self.board[j][column] != "o":
                                self.board[j][column] = color
                    break

            # checking up cells
            for i in range(row):
                if self.board[i][column] == color:
                    update = True
                    for j in range(i + 1, row):
                        if self.board[j][column] == "o":
                            update = False
                            break

                    if update:
                        for j in range(i + 1, row):
                            if self.board[j][column] != color and self.board[j][column] != "o":
                                self.board[j][column] = color
                    break

            # checking right cells
            for i in range(column + 1, 8):
                if self.board[row][i] == color:
                    update = True
                    for j in range(column + 1, i):
                        if self.board[row][j] == "o":
                            update = False
                            break

                    if update:
                        for j in range(column + 1, i):
                            if self.board[row][j] != color and self.board[row][j] != "o":
                                self.board[row][j] = color
                    break

            # checking left cells
            for i in range(column):
                if self.board[row][i] == color:
                    update = True
                    for j in range(i + 1, column):
                        if self.board[row][j] == "o":
                            update = False
                            break

                    if update:
                        for j in range(i + 1, column):
                            if self.board[row][j] != color and self.board[row][j] != "o":
                                self.board[row][j] = color
                    break

        return self

    def game_over(self):
        white = 0
        black = 0
        for i in range(8):
            for j in range(8):
                if self.board[i][j] == 'W':
                    white += 1
                elif self.board[i][j] == 'B':
                    black += 1

        if white > black and white + black == 64:
            return 'W'  # white wins
        elif black > white and white + black == 64:
            return 'B'  # black wins
        elif white == black and white + black == 64:
            return 'D'  # draw
        else:
            return 'N'  # game not over yet

    def get_all_valid_moves(self, color):
        valid_moves = []
        for i in range(8):
            for j in range(8):
                if self.board[i][j] == color:
                    cnt = 0
                    for r in range(i + 1, 8):  # down
                        if self.board[r][j] != 'o' and self.board[r][j] != color:
                            cnt += 1
                        elif self.board[r][j] == 'o' and cnt > 0:
                            valid_moves.append([r, j])
                            break
                        else:
                            break
                    cnt = 0
                    for r in range(i - 1, -1, -1):  # up
                        if self.board[r][j] != 'o' and self.board[r][j] != color:
                            cnt += 1
                        elif self.board[r][j] == 'o' and cnt > 0:
                            valid_moves.append([r, j])
                            break
                        else:
                            break
                    cnt = 0
                    for c in range(j + 1, 8):  # right
                        if self.board[i][c] != 'o' and self.board[i][c] != color:
                            cnt += 1
                        elif self.board[i][c] == 'o' and cnt > 0:
                            valid_moves.append([i, c])
                            break
                        else:
                            break
                    cnt = 0
                    for c in range(j - 1, -1, -1):  # left
                        if self.board[i][c] != 'o' and self.board[i][c] != color:
                            cnt += 1
                        elif self.board[i][c] == 'o' and cnt > 0:
                            valid_moves.append([i, c])
                            break
                        else:
                            break
        return valid_moves

    def display_board(self):
        for i in range(8):
            print(" ")
            for j in range(8):
                print(f"{self.board[i][j]:>2}", end="")
        print()

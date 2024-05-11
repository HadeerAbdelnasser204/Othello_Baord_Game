from player import Player

class Board :
    def __init__(self):
        self.board = [[0]*8 for _ in range(8)]
        self.board[3][3] = "W"
        self.board[3][4] = "B"
        self.board[4][4] = "W"
        self.board[4][3] = "B"
        



   
    def updateBoard(self, row, column, player):
        # updating logic  
        if self.board[row][column] == 0 :
            self.board[row][column] = player.color
            # checking down cells
            for i in range(row+1, 8):
                if self.board[i][column] == player.color:
                    for j in range(row+1, i):
                        if self.board[j][column] != player.color and self.board[j][column] != 0:
                            self.board[j][column] = player.color
                    
                        else:
                            break
                    break
            # checking up cells
            for i in range(row):
                if self.board[i][column] == player.color:
                    for j in range(i, row):
                        if self.board[j][column] != player.color and self.board[j][column] != 0:
                            self.board[j][column] = player.color
                        else:
                            break
                    break
            # checking right cells
            for i in range(column+1, 8):
                if self.board[row][i] == player.color:
                    for j in range(column+1, i):
                        if self.board[row][j] != player.color and self.board[row][j] != 0:
                            self.board[row][j] = player.color
                        else:
                            break
                    break
            # checking left cells
            for i in range(column):
                if self.board[row][i] == player.color:
                    for j in range(i, column):
                        if self.board[row][j] != player.color and self.board[row][j] != 0:
                            self.board[row][j] = player.color
                        else:
                            break
                    break
        self.display_board()
        return
    
    def updateCoins(self, player1, player2):
        player1.collected = 0
        player2.collected = 0
        for i in range(8):
            for j in range(8):
                if self.board[i][j] == player1.color:
                    player1.collected += 1
                elif self.board[i][j] == player2.color:
                    player2.collected += 1
                    



        
    
    def gameOver(self, player1, player2):  
        full_cells = 0
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0:
                    full_cells +=1 
        if full_cells == 64 or player1.no_coins == 0 or player2.no_coins == 0 :
            return True
        
    def draw(self, player1, player2):
        if self.gameOver(player1, player2) :
            if player1.collected == player2.collected :
                return True          

    def winner(self, player1, player2):
        
        for i in range(8):
            for j in range(8):
                if self.board[i][j] == player1.color:
                    player1.collected +=1 
                elif self.board[i][j] == player2.color:
                    player2.collected +=1  
                else:
                    continue

        if self.gameOver(player1, player2) :
            if player1.collected > player2.collected :
                # print("player1 won")
                return True
            elif player1.collected < player2.collected :
                # print("player2 won")
                return False
            else :
                self.draw(player1, player2)
                 
    def display_board(self):
        for i in range(8):
            print(" ")
            for j in range(8):
                print(f"{self.board[i][j]:>2}", end="")
        print()




b1 = Board()
player1 = Player("W")
player2 = Player("B")

# b1.updateBoard(5,5,player1)
# b1.updateBoard(4,5,player2)
# b1.updateBoard(3,5,player1)
# b1.updateBoard(3,4,player2)
# b1.updateBoard(3,3,player1)

# b1.winner(player1, player2)
b1.display_board()
        

from player import Player

class Board :
    
    def __init__(self):
        self.board = [[1]*8 for _ in range(8)]

        
    def updateBoard(self, row, column, player):
        # updating logic
        self.display_board()
        return
    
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
            if player1.no_coins == player2.no_coins :
                print("wasalna")
                return True
            

    def winner(self, player1, player2):
        if self.gameOver(player1, player2) :
            if player1.no_coins > player2.no_coins :
                print("player1 won")
                return True
            elif player2.no_coins > player1.no_coins :
                print("player2 won")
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
player1 = Player()
player2 = Player()

b1.winner(player1, player2)

        

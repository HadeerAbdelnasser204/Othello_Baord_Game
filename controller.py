from player import Player

from board import Board

class Controller:
    def __init__(self, board, player1, player2):
        self.board = board
        self.player1 = player1
        self.player2 = player2

    def getMove(self, player) :
     self.board  

    def run(self):
        print("Welcome to Othello Game!")
        self.player1.color = input("Choose your color: White(W) or Black(B)")
        if self.player1.color == "W" :
           self.player2.color = "B"
        else:
           self.player2.color = "W"
        self.board.display_board()
        turn = False
        while not self.board.gameOver() :
            if turn : 
                row, column = int(input("Player1, Enter your next move x, y"))
                self.board.updateBoard(row, column, player)
                self.board.updateCoins(self.player1, self.player2)
            else:
                

        
            
              
               
        

        




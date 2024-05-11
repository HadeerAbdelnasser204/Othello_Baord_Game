
class Player:
    def __init__(self,color):
        self.no_coins = 30
        self.color = color
        self.collected = 0
        
        


class HumanPlayer(Player):
    def __init__(self):
         super.__init__(self)




class ComputerPlayer(Player):
     
    def __init__(self, color, difficulty):
            super().__init__(color)
            self.difficulty = difficulty























    
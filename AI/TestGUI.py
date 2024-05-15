import pygame
from pygame.locals import *
from player import ComputerPlayer, HumanPlayer
from board import Board

class GUIController:
    def __init__(self):
        self.board = Board()  
        self.player1 = None
        self.player2 = None
        self.current_player = None
        self.valid_moves = []

        # Pygame setup
        pygame.init()
        self.screen = pygame.display.set_mode((400, 400))
        pygame.display.set_caption("Othello")
        self.clock = pygame.time.Clock()

    def run(self):
        self.setup_game()
        running = True
        while running:
            if self.current_player == self.player2:
                self.handle_computer_move()
            
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == MOUSEBUTTONDOWN:
                    if self.current_player == self.player1:
                        self.handle_human_move(event.pos)
                    # elif self.current_player == self.player2:
                    #     self.handle_computer_move()

            self.render()
            pygame.display.flip()
            self.clock.tick(30)

        pygame.quit()

    def setup_game(self):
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
            self.current_player = self.player2
        else:
            self.player1 = HumanPlayer('B')
            self.player2 = ComputerPlayer('W')
            self.current_player = self.player1


       

    def handle_human_move(self, pos):
        row = pos[1] // 50
        col = pos[0] // 50
        if [row, col] in self.valid_moves:
            self.board.update_board(row, col, self.current_player.color)
            if not self.current_player.use_coin():
                print(f"{self.current_player.color} has run out of coins. Game over.")
                pygame.quit()
            self.current_player = self.player2 if self.current_player == self.player1 else self.player1
            self.valid_moves = self.board.get_all_valid_moves(self.current_player.color)
            if isinstance(self.current_player, ComputerPlayer):
                self.render()  # Update the display
                pygame.display.flip()
                pygame.time.delay(2000)  # Wait for 20 seconds
                self.handle_computer_move()

    def handle_computer_move(self):
        row, col = self.current_player.make_move(self.board, 5)  # Adjust depth as needed
        self.board.update_board(row, col, self.current_player.color)
        if not self.current_player.use_coin():
            print(f"{self.current_player.color} has run out of coins. Game over.")
            pygame.quit()
        self.current_player = self.player1 if self.current_player == self.player2 else self.player2
        self.valid_moves = self.board.get_all_valid_moves(self.current_player.color)

    def render(self):
        self.screen.fill((0, 128, 0))  # Green background

        # Draw board
        for row in range(8):
            for col in range(8):
                pygame.draw.rect(self.screen, (0, 0, 0), (col*50, row*50, 50, 50), 1)
                if self.board.board[row][col] == 'W':
                    pygame.draw.circle(self.screen, (255, 255, 255), (col*50 + 25, row*50 + 25), 20)
                elif self.board.board[row][col] == 'B':
                    pygame.draw.circle(self.screen, (0, 0, 0), (col*50 + 25, row*50 + 25), 20)

        # Highlight valid moves
        for move in self.valid_moves:
            pygame.draw.circle(self.screen, (0, 255, 0), (move[1]*50 + 25, move[0]*50 + 25), 5)

        # Display current player
        font = pygame.font.Font(None, 36)
        text = font.render(f"{self.current_player.color}'s turn", True, (255, 255, 255))
        self.screen.blit(text, (10, 10))

        # Display remaining coins
        text = font.render(f"Remaining coins: {self.current_player.coins}", True, (255, 255, 255))
        self.screen.blit(text, (10, 50))

        # Check for valid moves
        self.valid_moves = self.board.get_all_valid_moves(self.current_player.color)
        if not self.valid_moves:
            self.current_player = self.player1 if self.current_player == self.player2 else self.player2

if __name__ == "__main__":
    pygame.init()  # Initialize Pygame
    controller = GUIController()
    controller.run()
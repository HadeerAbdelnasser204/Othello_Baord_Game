# Othello Board Game with Artificial Intelligence

## Project Overview

Othello (also known as Reversi) is a Python-based implementation of the classic two-player strategy board game, featuring an AI-powered computer player.

The project combines game development, Object-Oriented Programming, and Artificial Intelligence techniques to create a computer opponent capable of analyzing possible moves and selecting a strategic action.

## AI Implementation

The computer player uses the **Minimax Algorithm with Alpha-Beta Pruning** to evaluate possible game states and determine its next move.

### 1. Minimax Algorithm

Minimax explores possible future game states by considering two types of decisions:

- **Maximizing Player:** Attempts to maximize the evaluation score.
- **Minimizing Player:** Attempts to minimize the evaluation score.

This allows the computer to consider both its own moves and the opponent's possible responses.

### 2. Alpha-Beta Pruning

Alpha-Beta Pruning optimizes the Minimax search by eliminating branches that cannot influence the final decision.

It uses two values:

- **Alpha:** The best value currently guaranteed to the maximizing player.
- **Beta:** The best value currently guaranteed to the minimizing player.

This reduces unnecessary search operations.

### 3. Depth-Limited Search

The search algorithm uses a configurable depth parameter to control how many future moves are explored.

### 4. Evaluation Function

The utility function evaluates a board state by calculating the difference between the number of black and white pieces.

The evaluation is adjusted according to the computer player's color.

## Technologies & Concepts

- Python
- Object-Oriented Programming (OOP)
- Artificial Intelligence
- Minimax Algorithm
- Alpha-Beta Pruning
- Game Tree Search
- Heuristic Evaluation
- Recursive Algorithms

## Project Structure

```text
Othello_Board_Game/
│
├── AI/
│   ├── TestGUI.py
│   ├── board.py
│   ├── controller.py
│   ├── main.py
│   └── player.py
│
└── README.md
```

## Key Learning Outcomes

- Implementing AI decision-making algorithms.
- Understanding adversarial search and game trees.
- Applying Minimax and Alpha-Beta Pruning.
- Developing recursive search algorithms.
- Using Object-Oriented Programming to organize game components.
- Evaluating possible game states using a utility function.

## Getting Started

Clone the repository:

```bash
git clone [YOUR_REPOSITORY_URL]
```

Navigate to the project directory:

```bash
cd Othello_Board_Game
```

Run the game:

```bash
python AI/main.py
```


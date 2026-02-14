# Sudoku Game in Python

A complete, playable Sudoku game with a command-line interface (CLI), puzzle generation, and a backtracking solver.

## Features

- **Puzzle Generation**: Automatically generates new Sudoku puzzles with three difficulty levels: Easy, Medium, and Hard.
- **Backtracking Solver**: Includes a built-in solver that can complete any valid Sudoku board.
- **Move Validation**: Checks if moves follow Sudoku rules (row, column, and 3x3 square constraints).
- **Clue Protection**: Prevents players from overwriting the initial numbers provided in the puzzle.
- **Cell Clearing**: Allows players to clear their moves by entering `0`.

## Requirements

- Python 3.x

## How to Run

To start the game, run the following command in your terminal:

```bash
python3 sudoku.py
```

### Gameplay Instructions

1.  **Choose Difficulty**: When prompted, enter `easy`, `medium`, or `hard`.
2.  **Make a Move**:
    - Enter the **row number** (1-9).
    - Enter the **column number** (1-9).
    - Enter the **number** you want to place (1-9).
3.  **Clear a Cell**: Enter `0` as the number to clear a cell you previously filled.
4.  **Quit**: Enter `q` when prompted for a row to exit the game.

## Running Tests

The project includes a suite of unit tests to ensure the logic is correct. To run the tests, use:

```bash
python3 -m unittest test_sudoku.py
```

## File Structure

- `sudoku.py`: Main game logic and CLI.
- `test_sudoku.py`: Unit tests for the game logic.
- `.gitignore`: Excludes Python cache files.

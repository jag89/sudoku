import unittest
from sudoku import Sudoku

class TestSudoku(unittest.TestCase):
    def test_is_valid_row(self):
        board = [[0 for _ in range(9)] for _ in range(9)]
        board[0][0] = 5
        game = Sudoku(board)
        self.assertFalse(game.is_valid(0, 5, 5))
        self.assertTrue(game.is_valid(0, 5, 6))

    def test_is_valid_col(self):
        board = [[0 for _ in range(9)] for _ in range(9)]
        board[0][0] = 5
        game = Sudoku(board)
        self.assertFalse(game.is_valid(5, 0, 5))
        self.assertTrue(game.is_valid(5, 0, 6))

    def test_is_valid_square(self):
        board = [[0 for _ in range(9)] for _ in range(9)]
        board[0][0] = 5
        game = Sudoku(board)
        self.assertFalse(game.is_valid(1, 1, 5))
        self.assertTrue(game.is_valid(1, 1, 6))

    def test_is_valid_zero(self):
        board = [[0 for _ in range(9)] for _ in range(9)]
        board[0][0] = 5
        game = Sudoku(board)
        self.assertTrue(game.is_valid(0, 0, 0))

    def test_is_valid_same_pos(self):
        board = [[0 for _ in range(9)] for _ in range(9)]
        board[0][0] = 5
        game = Sudoku(board)
        self.assertTrue(game.is_valid(0, 0, 5))

    def test_initial_board_protection_logic(self):
        board = [[0 for _ in range(9)] for _ in range(9)]
        board[0][0] = 5
        game = Sudoku(board)
        self.assertEqual(game.initial_board[0][0], 5)
        self.assertEqual(game.initial_board[0][1], 0)

    def test_solve(self):
        # A simple solvable board
        board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        game = Sudoku(board)
        self.assertTrue(game.solve())
        self.assertTrue(game.is_finished())

    def test_generate_full_board(self):
        game = Sudoku()
        game.generate_full_board()
        self.assertTrue(game.is_finished())
        # Check if it's a valid board
        for r in range(9):
            for c in range(9):
                val = game.board[r][c]
                game.board[r][c] = 0
                self.assertTrue(game.is_valid(r, c, val))
                game.board[r][c] = val

if __name__ == "__main__":
    unittest.main()

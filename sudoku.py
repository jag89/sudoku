import random
import copy

class Sudoku:
    def __init__(self, board=None):
        if board:
            self.board = board
        else:
            self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.initial_board = copy.deepcopy(self.board)

    def is_valid(self, row, col, num):
        # If num is 0, it's always valid (clearing a cell)
        if num == 0:
            return True

        # Check row
        for x in range(9):
            if x != col and self.board[row][x] == num:
                return False

        # Check column
        for x in range(9):
            if x != row and self.board[x][col] == num:
                return False

        # Check 3x3 square
        start_row = row - row % 3
        start_col = col - col % 3
        for i in range(3):
            for j in range(3):
                r, c = i + start_row, j + start_col
                if (r != row or c != col) and self.board[r][c] == num:
                    return False

        return True

    def solve(self, randomize=False):
        find = self.find_empty()
        if not find:
            return True
        else:
            row, col = find

        nums = list(range(1, 10))
        if randomize:
            random.shuffle(nums)

        for i in nums:
            if self.is_valid(row, col, i):
                self.board[row][col] = i

                if self.solve(randomize):
                    return True

                self.board[row][col] = 0

        return False

    def find_empty(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return (i, j)
        return None

    def generate_full_board(self):
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.fill_diagonal()
        self.solve(randomize=True)
        self.initial_board = copy.deepcopy(self.board)

    def fill_diagonal(self):
        for i in range(0, 9, 3):
            self.fill_box(i, i)

    def fill_box(self, row, col):
        for i in range(3):
            for j in range(3):
                while True:
                    num = random.randint(1, 9)
                    if self.unused_in_box(row, col, num):
                        break
                self.board[row + i][col + j] = num

    def unused_in_box(self, row_start, col_start, num):
        for i in range(3):
            for j in range(3):
                if self.board[row_start + i][col_start + j] == num:
                    return False
        return True

    def create_puzzle(self, difficulty="medium"):
        self.generate_full_board()
        if difficulty == "easy":
            remove_count = 30
        elif difficulty == "hard":
            remove_count = 50
        else:
            remove_count = 40

        while remove_count > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if self.board[row][col] != 0:
                self.board[row][col] = 0
                remove_count -= 1
        self.initial_board = copy.deepcopy(self.board)

    def display_board(self):
        print("\n    1 2 3   4 5 6   7 8 9")
        print("  +-------+-------+-------+")
        for i in range(9):
            if i % 3 == 0 and i != 0:
                print("  +-------+-------+-------+")
            print(f"{i+1} | ", end="")
            for j in range(9):
                if j % 3 == 0 and j != 0:
                    print("| ", end="")
                val = self.board[i][j]
                display_val = str(val) if val != 0 else "."
                if j == 8:
                    print(display_val + " |")
                else:
                    print(display_val + " ", end="")
        print("  +-------+-------+-------+")

    def is_finished(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return False
                # Double check validity
                val = self.board[i][j]
                if not self.is_valid(i, j, val):
                    return False
        return True

def play():
    print("Welcome to Sudoku!")
    difficulty = input("Choose difficulty (easy, medium, hard): ").lower()
    if difficulty not in ["easy", "medium", "hard"]:
        difficulty = "medium"

    game = Sudoku()
    game.create_puzzle(difficulty)

    print("\nInstructions: Enter row, column, and number (1-9). Enter 0 for number to clear a cell.")

    while not game.is_finished():
        game.display_board()
        try:
            row_input = input("Enter row (1-9) or 'q' to quit: ")
            if row_input.lower() == 'q':
                break
            row = int(row_input) - 1
            col = int(input("Enter column (1-9): ")) - 1
            num = int(input("Enter number (0-9): "))

            if not (0 <= row <= 8 and 0 <= col <= 8 and 0 <= num <= 9):
                print("Invalid input! Please enter values within the specified range.")
                continue

            if game.initial_board[row][col] != 0:
                print("Invalid move! You cannot change the initial puzzle clues.")
                continue

            if game.is_valid(row, col, num):
                game.board[row][col] = num
            else:
                print("Invalid move! This number already exists in the row, column, or 3x3 square.")
        except ValueError:
            print("Invalid input! Please enter numbers.")

    if game.is_finished():
        print("Congratulations! You solved the Sudoku!")
        game.display_board()
    else:
        print("Game over. Thanks for playing!")

if __name__ == "__main__":
    play()

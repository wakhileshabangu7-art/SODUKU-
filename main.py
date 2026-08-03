import random
import copy


def print_board(board):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)

        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")

            print(board[i][j] if board[i][j] != 0 else ".", end=" ")
        print()


def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None



def is_valid(board, num, pos):
    row, col = pos

    # Row
    if num in board[row]:
        return False

    # Column
    for i in range(9):
        if board[i][col] == num:
            return False

    # Box
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y*3, box_y*3 + 3):
        for j in range(box_x*3, box_x*3 + 3):
            if board[i][j] == num:
                return False

    return True


def solve(board):
    empty = find_empty(board)
    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False



def fill_board(board):
    empty = find_empty(board)
    if not empty:
        return True

    row, col = empty

    numbers = list(range(1, 10))
    random.shuffle(numbers)

    for num in numbers:
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if fill_board(board):
                return True

            board[row][col] = 0

    return False


def remove_numbers(board, difficulty="medium"):
    levels = {
        "easy": 30,
        "medium": 40,
        "hard": 50
    }

    remove_count = levels.get(difficulty, 40)

    while remove_count > 0:
        row = random.randint(0, 8)
        col = random.randint(0, 8)

        if board[row][col] != 0:
            board[row][col] = 0
            remove_count -= 1

    return board



def generate_sudoku(difficulty="medium"):
    board = [[0]*9 for _ in range(9)]

    fill_board(board)  # create full solution
    solution = copy.deepcopy(board)

    remove_numbers(board, difficulty)

    return board, solution



difficulty = "medium"  # change to easy / medium / hard

puzzle, solution = generate_sudoku(difficulty)

print("\n🧩 Generated Sudoku Puzzle:\n")
print_board(puzzle)

print("\n✅ Solved Sudoku:\n")
print_board(solution)

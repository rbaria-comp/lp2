def solve_n_queens(n):
    board = [-1] * n   # board[i] = column position of queen in row i
    solutions = []

    def is_safe(row, col):
        for i in range(row):
            # Same column
            if board[i] == col:
                return False
            # Same diagonal
            if abs(board[i] - col) == abs(i - row):
                return False
        return True

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return

        for col in range(n):
            if is_safe(row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1  # Backtrack

    backtrack(0)
    return solutions


# Print board nicely
def print_board(solution):
    n = len(solution)
    for i in range(n):
        row = ['.'] * n
        row[solution[i]] = 'Q'
        print(' '.join(row))
    print()


# Example usage
n = 4
solutions = solve_n_queens(n)

print(f"Total solutions: {len(solutions)}\n")

for sol in solutions:
    print_board(sol)

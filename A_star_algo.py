import heapq

# Goal state
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

# Moves
MOVES = {
    "UP": -3,
    "DOWN": 3,
    "LEFT": -1,
    "RIGHT": 1
}

# Heuristic: Number of misplaced tiles
def heuristic(state):
    misplaced = 0
    for i in range(9):
        if state[i] != 0 and state[i] != GOAL[i]:
            misplaced += 1
    return misplaced


# Generate neighbors
def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)

    for move, change in MOVES.items():
        new_index = zero_index + change

        # Boundary conditions
        if move == "LEFT" and zero_index % 3 == 0:
            continue
        if move == "RIGHT" and zero_index % 3 == 2:
            continue
        if 0 <= new_index < 9:
            new_state = list(state)
            new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]
            neighbors.append((tuple(new_state), move))

    return neighbors


# A* Search
def a_star(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start, []))
    visited = set()

    while pq:
        f, g, current, path = heapq.heappop(pq)

        if current == GOAL:
            return path

        if current in visited:
            continue
        visited.add(current)

        for neighbor, move in get_neighbors(current):
            if neighbor not in visited:
                g_new = g + 1
                h_new = heuristic(neighbor)
                f_new = g_new + h_new
                heapq.heappush(pq, (f_new, g_new, neighbor, path + [move]))

    return None


# Print state
def print_state(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


# Example start state
start_state = (1, 2, 3,
               4, 0, 6,
               7, 5, 8)

# Run
solution = a_star(start_state)

if solution:
    print("Solution Moves:", solution)
else:
    print("No solution found")

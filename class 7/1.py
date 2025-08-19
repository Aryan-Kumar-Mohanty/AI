import heapq

# Define goal state
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Possible moves in (row, col) format
MOVES = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1),
}

class PuzzleState:
    def __init__(self, board, parent=None, move="", depth=0, cost=0, heuristic=0):
        self.board = board
        self.parent = parent
        self.move = move
        self.depth = depth
        self.cost = cost
        self.heuristic = heuristic
        self.priority = self.cost + self.heuristic  # A* (f = g + h)

    def __lt__(self, other):
        return self.priority < other.priority  # Priority queue comparison

    def __eq__(self, other):
        return self.board == other.board

    def __hash__(self):
        return hash(self.board)

def misplaced_tiles(board):
    """Heuristic H1: Count of misplaced tiles"""
    return sum(1 for i in range(9) if board[i] and board[i] != GOAL_STATE[i])

def manhattan_distance(board):
    """Heuristic H2: Sum of Manhattan distances of all tiles from goal positions"""
    distance = 0
    for i in range(9):
        if board[i] == 0:
            continue  # Ignore empty tile
        goal_index = GOAL_STATE.index(board[i])
        x1, y1 = divmod(i, 3)  # Current position
        x2, y2 = divmod(goal_index, 3)  # Goal position
        distance += abs(x1 - x2) + abs(y1 - y2)
    return distance

def get_neighbors(state):
    """Generate possible moves from the current state"""
    neighbors = []
    zero_index = state.board.index(0)
    x, y = divmod(zero_index, 3)

    for move, (dx, dy) in MOVES.items():
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_board = list(state.board)
            swap_index = nx * 3 + ny
            new_board[zero_index], new_board[swap_index] = new_board[swap_index], new_board[zero_index]
            neighbors.append(PuzzleState(tuple(new_board), state, move, state.depth + 1))
    
    return neighbors

def solve_puzzle(start_state, heuristic_func):
    """A* Search to solve the 8-puzzle"""
    start = PuzzleState(start_state, heuristic=heuristic_func(start_state))
    frontier = []
    heapq.heappush(frontier, start)
    explored = set()
    nodes_explored = 0

    while frontier:
        current = heapq.heappop(frontier)
        nodes_explored += 1

        if current.board == GOAL_STATE:
            solution_path = []
            while current.parent:
                solution_path.append(current.move)
                current = current.parent
            return solution_path[::-1], nodes_explored, len(solution_path)

        explored.add(current.board)

        for neighbor in get_neighbors(current):
            if neighbor.board in explored:
                continue
            neighbor.cost = current.depth + 1
            neighbor.heuristic = heuristic_func(neighbor.board)
            heapq.heappush(frontier, neighbor)

    return None, nodes_explored, 0  # No solution found

# Example usage:
start_state = (1, 2, 3, 4, 0, 5, 7, 8, 6)  # Example start state

solution_h1, nodes_h1, depth_h1 = solve_puzzle(start_state, misplaced_tiles)
solution_h2, nodes_h2, depth_h2 = solve_puzzle(start_state, manhattan_distance)

print(f"A* with H1 (Misplaced Tiles):\n Solution: {solution_h1}, Nodes Explored: {nodes_h1}, Solution Depth: {depth_h1}")
print(f"A* with H2 (Manhattan Distance):\n Solution: {solution_h2}, Nodes Explored: {nodes_h2}, Solution Depth: {depth_h2}")

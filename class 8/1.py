import heapq
import math
import matplotlib.pyplot as plt
import numpy as np
from collections import deque

# Define heuristics
def manhattan_distance(a, b):
    """Heuristic for A*: Manhattan distance (no diagonal moves)"""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def euclidean_distance(a, b):
    """Heuristic for A*: Euclidean distance (allows diagonal moves)"""
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

# A* Algorithm
def astar_search(grid, start, goal, heuristic):
    rows, cols = len(grid), len(grid[0])
    moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Right, Down, Left, Up

    open_set = []
    heapq.heappush(open_set, (0, start))  # (priority, node)

    g_cost = {start: 0}
    came_from = {start: None}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return path[::-1]  # Return reversed path

        for dx, dy in moves:
            neighbor = (current[0] + dx, current[1] + dy)

            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and grid[neighbor[0]][neighbor[1]] == 0:
                new_g = g_cost[current] + 1
                
                if neighbor not in g_cost or new_g < g_cost[neighbor]:
                    g_cost[neighbor] = new_g
                    priority = new_g + heuristic(neighbor, goal)
                    heapq.heappush(open_set, (priority, neighbor))
                    came_from[neighbor] = current

    return None  # No path found

# BFS Algorithm
def bfs_search(grid, start, goal):
    queue = deque([start])
    came_from = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            neighbor = (current[0] + dx, current[1] + dy)

            if neighbor not in came_from and 0 <= neighbor[0] < len(grid) and 0 <= neighbor[1] < len(grid[0]) and grid[neighbor[0]][neighbor[1]] == 0:
                queue.append(neighbor)
                came_from[neighbor] = current

    return None  # No path found

# UCS Algorithm
def ucs_search(grid, start, goal):
    open_set = [(0, start)]  # (cost, node)
    came_from = {start: None}
    cost_so_far = {start: 0}

    while open_set:
        current_cost, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            neighbor = (current[0] + dx, current[1] + dy)

            if 0 <= neighbor[0] < len(grid) and 0 <= neighbor[1] < len(grid[0]) and grid[neighbor[0]][neighbor[1]] == 0:
                new_cost = current_cost + 1
                
                if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                    cost_so_far[neighbor] = new_cost
                    heapq.heappush(open_set, (new_cost, neighbor))
                    came_from[neighbor] = current

    return None  # No path found

# Visualization Function
def plot_path(grid, path, title="Path Visualization"):
    grid = np.array(grid, dtype=float)
    for (x, y) in path:
        grid[x, y] = 0.5  # Mark path with a different shade

    plt.imshow(grid, cmap="gray_r")
    plt.title(title)
    plt.show()

# Define the grid map (0 = free, 1 = obstacle)
grid = [
    [0, 0, 0, 1, 0, 0],
    [0, 1, 0, 1, 0, 0],
    [0, 0, 0, 0, 1, 0],
    [1, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 0]
]

start = (0, 0)  # Starting position (S)
goal = (4, 5)   # Goal position (G)

# Run the pathfinding algorithms
path_a_star = astar_search(grid, start, goal, manhattan_distance)
path_bfs = bfs_search(grid, start, goal)
path_ucs = ucs_search(grid, start, goal)

# Plot the paths
plot_path(grid, path_a_star, "A* Path (Manhattan Heuristic)")
plot_path(grid, path_bfs, "BFS Path")
plot_path(grid, path_ucs, "UCS Path")

# Print results
print("A* Path:", path_a_star)
print("BFS Path:", path_bfs)
print("UCS Path:", path_ucs)

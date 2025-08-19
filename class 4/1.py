
maze = [
    ['F', 'E', ' ', ' ', 'M', 'N'],
    [' ', 'D', ' ', 'K', 'L', ' '],
    ['B', 'C', 'G', 'H', ' ', ' '],
    ['A', ' ', ' ', 'I', 'J', ' ']
]


def build_graph(maze):
    rows, cols = len(maze), len(maze[0])
    graph = {}
    
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] != ' ':  # Valid positions only
                neighbors = []
                for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] != ' ':
                        neighbors.append((nr, nc))
                graph[(r, c)] = neighbors
    return graph

# BFS Algorithm
def bfs(graph, start, end):
    visited = set()
    queue = [(start, [start])]  # Queue stores (current_node, path)
    
    while queue:
        current, path = queue.pop(0)
        if current == end:
            return path  # Return the path if we reach the end
        
        if current not in visited:
            visited.add(current)
            for neighbor in graph.get(current, []):
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))
    
    return None  # Return None if no path is found

# DFS Algorithm
def dfs(graph, start, end):
    visited = set()
    
    def dfs_helper(node, path):
        if node == end:
            return path  # Return the path if we reach the end
        
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                result = dfs_helper(neighbor, path + [neighbor])
                if result:
                    return result  # Return the path if a valid path is found
        
        return None  # Return None if no path is found
    
    return dfs_helper(start, [start])

# Build the graph from the maze
graph = build_graph(maze)

# Define start and end points
start = (3, 0)  # 'A'
end = (0, 5)    # 'N'

# Test BFS
bfs_path = bfs(graph, start, end)
bfs_cost = len(bfs_path) - 1 if bfs_path else None  # Cost is the number of edges
print("BFS Path:", bfs_path)
print("BFS Cost:", bfs_cost)

# Test DFS
dfs_path = dfs(graph, start, end)
dfs_cost = len(dfs_path) - 1 if dfs_path else None  # Cost is the number of edges
print("DFS Path:", dfs_path)
print("DFS Cost:", dfs_cost)

# Determine the more efficient algorithm
if bfs_cost is not None and dfs_cost is not None:
    if bfs_cost < dfs_cost:
        print("BFS is more efficient.")
    elif dfs_cost < bfs_cost:
        print("DFS is more efficient.")
    else:
        print("Both algorithms are equally efficient.")
elif bfs_cost is not None:
    print("Only BFS found a path.")
elif dfs_cost is not None:
    print("Only DFS found a path.")
else:
    print("Neither algorithm found a path.")

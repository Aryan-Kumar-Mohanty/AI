from collections import deque
import heapq

# Graph representation as an adjacency list
graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'D': 2, 'E': 5},
    'C': {'A': 4, 'F': 3},
    'D': {'B': 2},
    'E': {'B': 5, 'F': 2},
    'F': {'C': 3, 'E': 2}
}

# Depth-First Search (DFS)
def dfs(graph, start, goal):
    stack = [(start, [start])]
    visited = set()

    while stack:
        node, path = stack.pop()
        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return path

        for neighbor in graph[node]:
            stack.append((neighbor, path + [neighbor]))

    return None  # If no path found

# Breadth-First Search (BFS)
def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        node, path = queue.popleft()
        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return path

        for neighbor in graph[node]:
            queue.append((neighbor, path + [neighbor]))

    return None  # If no path found

# Uniform Cost Search (UCS)
def ucs(graph, start, goal):
    priority_queue = [(0, start, [start])]  # (cost, node, path)
    visited = {}

    while priority_queue:
        cost, node, path = heapq.heappop(priority_queue)

        if node in visited and visited[node] <= cost:
            continue
        visited[node] = cost

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node].items():
            heapq.heappush(priority_queue, (cost + edge_cost, neighbor, path + [neighbor]))

    return None  # If no path found

# Example usage
start_node, goal_node = 'A', 'F'
print("DFS Path:", dfs(graph, start_node, goal_node))
print("BFS Path:", bfs(graph, start_node, goal_node))
print("UCS Path and Cost:", ucs(graph, start_node, goal_node))
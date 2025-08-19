"Assignment 4: Uniform Cost Search for Optimal Path"
import heapq
from collections import deque

class Graph:
    def __init__(self):
        self.adjacency_list = {}

    def add_edge(self, u, v, cost):
        if u not in self.adjacency_list:
            self.adjacency_list[u] = []
        if v not in self.adjacency_list:
            self.adjacency_list[v] = []
        self.adjacency_list[u].append((v, cost))
        self.adjacency_list[v].append((u, cost))  # For undirected graphs

    def uniform_cost_search(self, start, goal):
        pq = []
        heapq.heappush(pq, (0, start))  # (cost, node)
        visited = set()
        path = {}
        costs = {start: 0}

        while pq:
            current_cost, current_node = heapq.heappop(pq)

            if current_node in visited:
                continue
            visited.add(current_node)

            if current_node == goal:
                # Reconstruct path
                optimal_path = []
                while current_node is not None:
                    optimal_path.append(current_node)
                    current_node = path.get(current_node)
                return optimal_path[::-1], current_cost

            for neighbor, edge_cost in self.adjacency_list[current_node]:
                if neighbor not in visited:
                    new_cost = current_cost + edge_cost
                    if new_cost < costs.get(neighbor, float('inf')):
                        costs[neighbor] = new_cost
                        heapq.heappush(pq, (new_cost, neighbor))
                        path[neighbor] = current_node

        return None, float('inf')

    def bfs(self, start, goal):
        queue = deque([start])
        visited = set()
        path = {start: None}

        while queue:
            current_node = queue.popleft()

            if current_node in visited:
                continue
            visited.add(current_node)

            if current_node == goal:
                # Reconstruct path
                bfs_path = []
                while current_node is not None:
                    bfs_path.append(current_node)
                    current_node = path.get(current_node)
                return bfs_path[::-1]

            for neighbor, _ in self.adjacency_list[current_node]:
                if neighbor not in visited and neighbor not in queue:
                    queue.append(neighbor)
                    path[neighbor] = current_node

        return None

# Example Usage
if __name__ == "__main__":
    graph = Graph()
    graph.add_edge("A", "B", 1)
    graph.add_edge("A", "C", 4)
    graph.add_edge("B", "C", 2)
    graph.add_edge("B", "D", 6)
    graph.add_edge("C", "D", 3)

    start_node = "A"
    goal_node = "D"

    # Uniform Cost Search
    ucs_path, ucs_cost = graph.uniform_cost_search(start_node, goal_node)
    print(f"UCS Path: {ucs_path}, Cost: {ucs_cost}")

    # BFS (treating as unweighted)
    bfs_path = graph.bfs(start_node, goal_node)
    print(f"BFS Path: {bfs_path}")

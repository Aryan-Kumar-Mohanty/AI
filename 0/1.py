from queue import Queue
import heapq
import random

# Graph Representation (Adjacency List)
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B', 'H'],
    'F': ['C'],
    'G': ['C'],
    'H': ['E']
}

# 1. Breadth-First Search (BFS)
def bfs(start, goal):
    visited = set()
    queue = Queue()
    queue.put([start])
    
    while not queue.empty():
        path = queue.get()
        node = path[-1]
        
        if node == goal:
            return path
        
        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbor)
                queue.put(new_path)
    return None

# 2. Depth-First Search (DFS)
def dfs(start, goal, path=None, visited=None):
    if path is None:
        path = []
    if visited is None:
        visited = set()
    
    path.append(start)
    visited.add(start)
    
    if start == goal:
        return path
    
    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            result = dfs(neighbor, goal, path.copy(), visited.copy())
            if result:
                return result
    return None

# 3. A* Search Algorithm (Heuristic-Based)
heuristic = {
    'A': 6, 'B': 4, 'C': 4, 'D': 2, 'E': 3, 'F': 3, 'G': 2, 'H': 1
}

def astar(start, goal):
    open_list = []
    heapq.heappush(open_list, (0 + heuristic[start], 0, [start]))
    closed_set = set()
    
    while open_list:
        _, cost, path = heapq.heappop(open_list)
        node = path[-1]
        
        if node == goal:
            return path
        
        if node not in closed_set:
            closed_set.add(node)
            for neighbor in graph.get(node, []):
                new_cost = cost + 1
                new_path = path + [neighbor]
                heapq.heappush(open_list, (new_cost + heuristic[neighbor], new_cost, new_path))
    return None

# 4. Genetic Algorithm (Basic Implementation)
def genetic_algorithm(target, population_size=10, generations=100, mutation_rate=0.1):
    def fitness(individual):
        return sum(1 for i, j in zip(individual, target) if i == j)
    
    def mutate(individual):
        return ''.join(c if random.random() > mutation_rate else random.choice('abcdefghijklmnopqrstuvwxyz') for c in individual)
    
    def crossover(parent1, parent2):
        point = random.randint(0, len(target) - 1)
        return parent1[:point] + parent2[point:]
    
    population = [''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=len(target))) for _ in range(population_size)]
    
    for _ in range(generations):
        population.sort(key=fitness, reverse=True)
        if population[0] == target:
            return population[0]
        new_population = [population[0], population[1]]
        while len(new_population) < population_size:
            p1, p2 = random.choices(population[:5], k=2)
            child = mutate(crossover(p1, p2))
            new_population.append(child)
        population = new_population
    return population[0]

# Example Usage
print("BFS Path:", bfs('A', 'H'))
print("DFS Path:", dfs('A', 'H'))
print("A* Path:", astar('A', 'H'))
print("Genetic Algorithm Result:", genetic_algorithm("hello"))

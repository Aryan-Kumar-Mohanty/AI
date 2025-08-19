 
import heapq

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def manhattan_distance(x1, y1, x2, y2):
    return abs(x1 - x2) + abs(y1 - y2)

def best_first_search(grid, start, treasure):
    pq = []
    
    visited = set()
    
    heapq.heappush(pq, (manhattan_distance(start[0], start[1], treasure[0], treasure[1]), start))
    visited.add(start)
    
    parent_map = {start: None}
    
    while pq:
        current_heuristic, current = heapq.heappop(pq)
        current_x, current_y = current
        
        if current == treasure:
            path = []
            while current is not None:
                path.append(current)
                current = parent_map[current]
            path.reverse()
            return path
        
        for dx, dy in DIRECTIONS:
            neighbor_x, neighbor_y = current_x + dx, current_y + dy
            
            if 0 <= neighbor_x < len(grid) and 0 <= neighbor_y < len(grid[0]) and (neighbor_x, neighbor_y) not in visited:
                visited.add((neighbor_x, neighbor_y))
                heapq.heappush(pq, (manhattan_distance(neighbor_x, neighbor_y, treasure[0], treasure[1]), (neighbor_x, neighbor_y)))
                parent_map[(neighbor_x, neighbor_y)] = (current_x, current_y)
    
    return None

grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)  
treasure = (4, 4)  
path = best_first_search(grid, start, treasure)

if path:
    print("Path to the treasure:", path)
else:
    print("No path to the treasure found.")
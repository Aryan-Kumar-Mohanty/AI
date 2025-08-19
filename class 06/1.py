 def bi_directional_bfs(graph, start, goal):
    if start == goal:
        return [start]

    queue_start = [start]  # Using a list as a queue
    queue_goal = [goal]
    visited_start = {start: None}
    visited_goal = {goal: None}

    while queue_start and queue_goal:
        # BFS from the start
        if queue_start:
            node_start = queue_start.pop(0)  # Simulates deque.popleft()
            for neighbor in graph.get(node_start, []):
                if neighbor not in visited_start:
                    visited_start[neighbor] = node_start
                    queue_start.append(neighbor)
                    if neighbor in visited_goal:
                        return reconstruct_path(visited_start, visited_goal, start, goal, neighbor)

        # BFS from the goal
        if queue_goal:
            node_goal = queue_goal.pop(0)  # Simulates deque.popleft()
            for neighbor in graph.get(node_goal, []):
                if neighbor not in visited_goal:
                    visited_goal[neighbor] = node_goal
                    queue_goal.append(neighbor)
                    if neighbor in visited_start:
                        return reconstruct_path(visited_start, visited_goal, start, goal, neighbor)

    return None  # No path found

def reconstruct_path(visited_start, visited_goal, start, goal, meet_point):
    path_start = []
    path_goal = []

    # Reconstruct the path from start to the meeting point
    node = meet_point
    while node is not None:
        path_start.append(node)
        node = visited_start[node]
    path_start.reverse()

    # Reconstruct the path from goal to the meeting point
    node = visited_goal[meet_point]
    while node is not None:
        path_goal.append(node)
        node = visited_goal[node]

    # Combine paths
    return path_start[:-1] + path_goal

# Example graph (adjacency list representation)
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Test the function
start_node = 'A'
goal_node = 'F'
path = bi_directional_bfs(graph, start_node, goal_node)

# Output the result
print("Shortest path from", start_node, "to", goal_node, ":", path)

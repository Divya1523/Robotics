from collections import deque

# Maze representation:
# 0 = open path, 1 = wall
# Example 6x6 maze
maze = [
    [0, 1, 0, 0, 0, 0],
    [0, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 1, 0],
    [1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 0],
]

# Start and Goal positions (row, col)
start = (0, 0)
goal = (5, 5)

# Possible moves: up, down, left, right
moves = [(0,1), (0,-1), (1,0), (-1,0)]

def bfs(maze, start, goal):
    rows, cols = len(maze), len(maze[0])
    visited = set()
    queue = deque([(start, [start])])  # (current_position, path_so_far)

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) == goal:
            return path  # Found shortest path

        if (x, y) in visited:
            continue

        visited.add((x, y))

        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 0:
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None  # No path found

# Run solver
solution = bfs(maze, start, goal)

# Print results
if solution:
    print("Path found:")
    print(solution)
    print("Number of steps:", len(solution)-1)
else:
    print("No path exists.")

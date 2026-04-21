from collections import deque
from src.core_logic import get_start_goal, get_neighbors, print_maze_with_path

def bfs(maze):
    start, goal = get_start_goal(maze)
    queue = deque([(start, [start])])  # (vị trí hiện tại, đường đi)
    visited = set([start])

    while queue:
        current, path = queue.popleft()

        # Nếu tới đích → trả về đường đi
        if current == goal:
            print_maze_with_path(maze, path, len(visited))
            return path

        # Duyệt các ô lân cận
        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    # Không tìm thấy đường
    return None
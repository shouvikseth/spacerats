import heapq
from constants import DIRECTIONS
from copy import deepcopy

def heuristic(start, goal):
    #Manhattan distance heuristic (no diagonal movement)
    return abs(start[0] - goal[0]) + abs(start[1] - goal[1])

def predict_fire_spread(fire_grid):
    #Predicts which cells will be on fire in the next step
    future_fire_grid = deepcopy(fire_grid)
    for x in range(len(fire_grid)):
        for y in range(len(fire_grid[0])):
            if fire_grid[x][y] == 1:  # Fire present
                for dx, dy in DIRECTIONS:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < len(fire_grid) and 0 <= ny < len(fire_grid[0]):
                        future_fire_grid[nx][ny] = 1  # Mark as burning in next step
    return future_fire_grid

def a_star(start, goal, grid, bot_type, avoid_fire=False, fire_grid=None):
    # BOT_4: Predict fire spread and avoid those areas
    if bot_type == 4:
        if fire_grid is not None:
            fire_grid = predict_fire_spread(fire_grid)
    nodes_unexplored = []  # Min-heap for pathfinding
    heapq.heappush(nodes_unexplored, (0, start))
    previous_node = {}
    cost = {start: 0}
    estimatedCost = {start: heuristic(start, goal)}
    while nodes_unexplored:  # Main loop for exploring nodes
        _, current = heapq.heappop(nodes_unexplored)
        if current == goal:  # If reached the goal
            path = []
            while current in previous_node:
                path.append(current)
                current = previous_node[current]
            return path[::-1]
        for dx, dy in DIRECTIONS:  # Explore the node
            neighbor = (current[0] + dx, current[1] + dy)
            if 0 <= neighbor[0] < len(grid) and 0 <= neighbor[1] < len(grid[0]) and grid[neighbor[0]][neighbor[1]] == 0:
                if avoid_fire and fire_grid is not None and fire_grid[neighbor[0]][neighbor[1]] == 1:
                    continue  # Avoid fire
                # BOT_4: Assign higher cost to paths near fire
                fire_risk = 0
                if bot_type == 4 and fire_grid is not None:
                    fire_risk = sum(
                        fire_grid[nx][ny] if 0 <= nx < len(fire_grid) and 0 <= ny < len(fire_grid[0]) else 0
                        for nx, ny in [(neighbor[0] + dx, neighbor[1] + dy) for dx, dy in DIRECTIONS]
                    )
                new_cost = cost[current] + 1 + fire_risk * (5 if bot_type == 4 else 0)  # BOT_4 avoids risky path
                if neighbor not in cost or new_cost < cost[neighbor]:
                    previous_node[neighbor] = current  # Tracking the path
                    cost[neighbor] = new_cost  # Updating cost
                    estimated_total = new_cost + heuristic(neighbor, goal)  # Priority queue update
                    heapq.heappush(nodes_unexplored, (estimated_total, neighbor))

    return None  

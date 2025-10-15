import numpy as np
import random
from constants import DIRECTIONS

class FireNode:
    def __init__(self, grid_size):
        self.grid_size = grid_size
        self.fire_grid = np.zeros((grid_size, grid_size), dtype=int)
    
    def ignite_fire(self, position):
        self.fire_grid[position] = 1 #set start fire node as 1

    def spread_fire(self, ship, q):
        new_fire_grid = self.fire_grid.copy()
        fire_cells = np.argwhere(self.fire_grid == 1)

        for x, y in fire_cells:
            for dx, dy in DIRECTIONS:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.grid_size and 0 <= ny < self.grid_size and ship[nx, ny] == 0:#spreads fire only to open spaces
                    k = sum(self.fire_grid[nx+dx, ny+dy] == 1 for dx, dy in DIRECTIONS # checks for directions
                            if 0 <= nx+dx < self.grid_size and 0 <= ny+dy < self.grid_size)
                    if random.random() < 1 - (1 - q) ** k:
                        new_fire_grid[nx, ny] = 1
        self.fire_grid = new_fire_grid #updates fire grid

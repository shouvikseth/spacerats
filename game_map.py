import numpy as np
import random
from constants import DIRECTIONS, WALL, OPEN

class GameMap:
    def __init__(self, size):
        self.size = size
        self.grid = np.ones((size, size), dtype=int)  # Start with walls

    def generate_ship(self):
        #Generates a maze using randomized Prim's algorithm.
        start_x, start_y = random.randint(1, self.size - 2), random.randint(1, self.size - 2)# chooses a random cell but avoids edges.
        self.grid[start_x, start_y] = OPEN
        candidates = [(start_x + dx, start_y + dy) for dx, dy in DIRECTIONS #finds all the adjacent cells and shuffles the candidates.
                      if 0 < start_x + dx < self.size - 1 and 0 < start_y + dy < self.size - 1]
        random.shuffle(candidates)
        while candidates:
            x, y = candidates.pop()
            if self.grid[x, y] == WALL:
                neighbors = sum(self.grid[x+dx, y+dy] == OPEN for dx, dy in DIRECTIONS 
                                if 0 <= x+dx < self.size and 0 <= y+dy < self.size)
                if neighbors == 1:
                    self.grid[x, y] = OPEN # convert walls to open list
                    candidates.extend([(x + dx, y + dy) for dx, dy in DIRECTIONS 
                                       if 0 < x + dx < self.size - 1 and 0 < y + dy < self.size - 1])
                    random.shuffle(candidates) #shuffles the candidates for randomness

    def place_objects(self):
        #Places bot, button, and fire start position randomly.
        open_cells = np.argwhere(self.grid == OPEN)
        bot_pos, button_pos, fire_start = random.sample(list(map(tuple, open_cells)), 3)
        return bot_pos, button_pos, fire_start

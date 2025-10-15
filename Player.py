
from constants import BOT_1, BOT_2, BOT_3, BOT_4
from util import a_star

class Player:
    def __init__(self, bot_type):
        self.bot_type = bot_type

    def move(self, ship, fire_grid, bot_pos, button_pos):
        if self.bot_type == BOT_1:
            return a_star(bot_pos, button_pos, ship,self.bot_type, avoid_fire=False)
        elif self.bot_type == BOT_2:
            return a_star(bot_pos, button_pos, ship,self.bot_type, avoid_fire=True, fire_grid=fire_grid)
        elif self.bot_type == BOT_3:
            expanded_fire_grid = fire_grid.copy()
            return a_star(bot_pos, button_pos, ship,self.bot_type, avoid_fire=True, fire_grid=expanded_fire_grid)
        elif self.bot_type == BOT_4:
            return a_star(bot_pos, button_pos, ship,self.bot_type, avoid_fire=True, fire_grid=fire_grid)

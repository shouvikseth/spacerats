
import matplotlib.pyplot as plt
from game_map import GameMap
from firenode import FireNode
from Player import Player
from config import GRID_SIZE, Q_VALUES

def run_simulation(bot_type, q):
    ship = GameMap(GRID_SIZE)
    ship.generate_ship()
    bot_pos, button_pos, fire_start = ship.place_objects()
    
    fire = FireNode(GRID_SIZE)
    fire.ignite_fire(fire_start)

    bot = Player(bot_type)
    for step in range(100):
        path = bot.move(ship.grid, fire.fire_grid, bot_pos, button_pos)
        if not path:
            return False
        bot_pos = path[0]
        if bot_pos == button_pos:
            return True
        fire.spread_fire(ship.grid, q)
        if fire.fire_grid[bot_pos] == 1:
            return False
    return False

if __name__ == "__main__":
    print("Starting simulation...")
    results = {i: [] for i in range(1, 5)}
    q_values = [i / 10 for i in range(11)]  # 0.0 to 1.0

    for q in q_values:
        print(f"Testing fire spread probability q = {q}")
        for bot in range(1, 5):
            success_rate = sum(run_simulation(bot, q) for _ in range(10)) / 10
            print(f"Bot {bot} success rate at q={q}: {success_rate * 100}%")
            results[bot].append(success_rate)

    # Plot success rates
    for bot, rates in results.items():
        plt.plot(q_values, rates, label=f"Bot {bot}")

    plt.xlabel("Fire Spread Probability (q)")
    plt.ylabel("Success Rate")
    plt.title("Bot Performance vs Fire Spread Probability")
    plt.legend()
    plt.show()
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time
from game_map import GameMap
from firenode import FireNode
from Player import Player
from config import GRID_SIZE

def run_simulation_streamlit(bot_type, q):
    ship = GameMap(GRID_SIZE)
    ship.generate_ship()
    bot_pos, button_pos, fire_start = ship.place_objects()
    
    fire = FireNode(GRID_SIZE)
    fire.ignite_fire(fire_start)

    bot = Player(bot_type)
    steps = []
    
    for step in range(100):
        step_grid = ship.grid.copy()
        step_grid[bot_pos] = 3 
        step_grid[button_pos] = 4  
        step_grid[fire.fire_grid == 1] = 2 
        
        steps.append(step_grid.copy())  
        
        path = bot.move(ship.grid, fire.fire_grid, bot_pos, button_pos)
        if not path:
            return steps  
        
        bot_pos = path[0]
        
        if bot_pos == button_pos:
            return steps 

        fire.spread_fire(ship.grid, q)
        if fire.fire_grid[bot_pos] == 1:
            return steps  

    return steps  


st.title("Fire bot Simulation")


bot_type = st.sidebar.selectbox("Choose Bot Strategy", [1, 2, 3, 4])
q_value = st.sidebar.slider("Fire Spread Probability (q)", 0.0, 1.0, 0.5, 0.1)


if st.button("Run Simulation"):
    st.write(f"🚀 Running Bot {bot_type} with Fire Spread Probability q = {q_value}...")

    
    simulation_steps = run_simulation_streamlit(bot_type, q_value)
    
    
    plot_placeholder = st.empty()

   
    for step, grid in enumerate(simulation_steps):
        fig, ax = plt.subplots(figsize=(6, 6))
        cmap = plt.get_cmap("coolwarm", 5)  
        ax.imshow(grid, cmap=cmap, origin="upper")
        ax.set_title(f"Step {step}")
        ax.set_xticks([])
        ax.set_yticks([])

        plot_placeholder.pyplot(fig)  
        plt.close(fig)
        
        time.sleep(0.2)  

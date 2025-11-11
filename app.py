import streamlit as st
import numpy as np
import pandas as pd
from model import CleaningModel
st.title("Cleaning Robot Simulation")

# --- USER INPUTS ---
st.sidebar.header("Simulation Parameters")
width = st.sidebar.number_input("Width", min_value=5, max_value=50, value=10)
height = st.sidebar.number_input("Height", min_value=5, max_value=50, value=10)
robots = st.sidebar.number_input("Cleaning Robots", min_value=1, max_value=20, value=3)
dirt_percent = st.sidebar.slider("Dirt Percentage", 0.0, 1.0, 0.4)
steps_to_run = st.sidebar.number_input("Steps to run", min_value=1, max_value=5000, value=500)

if st.sidebar.button("Run Simulation"):
    model = CleaningModel(width, height, robots, dirt_percent)
    model.run_model(steps_to_run)

    st.subheader("Simulation Results")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Initial Dirty Cells", model.dirty_initial_tails)
    col2.metric("Cleaned Cells", model.cleaned_cells)
    col3.metric("Robot Movements", model.total_movements)
    col4.metric("Steps Needed", model.steps_needed)

    # --- GRID VISUALIZATION ---
    st.subheader("Grid Visualization")

    grid = np.zeros((height, width))

    for contents, (x, y) in model.grid.coord_iter():
        agents_in_cell = contents

        has_dirty = any(getattr(a, "isDirty", False) for a in agents_in_cell)
        has_robot = any(type(a).__name__ == "CleaningRobot" for a in agents_in_cell)

        if has_dirty:
            grid[y][x] = 1
        if has_robot:
            grid[y][x] = 2
            
            
    df = pd.DataFrame(grid)

    st.dataframe(
        df.style
        .applymap(lambda v:
            "background-color: black" if v == 1 else
            "background-color: white"
        )
        .set_properties(**{
            "color": "transparent",
            "font-size": "0px"
        })
    )

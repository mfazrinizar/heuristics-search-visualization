import streamlit as st
import time
from typing import Dict, List
from src.core import Graph
from src.algorithms import AStarSearch, GBFSSearch, SearchState
from src.visualization import render_graph, render_step_info, render_comparison_export_button


def init_comparison_state(graph: Graph, start: str, goal: str, heuristic_type: str = "euclidean"):
    astar = AStarSearch(graph, start, goal, heuristic_type)
    gbfs = GBFSSearch(graph, start, goal, heuristic_type)
    
    return {
        "astar_states": list(astar.search()),
        "gbfs_states": list(gbfs.search()),
        "astar_idx": 0,
        "gbfs_idx": 0
    }


def render_comparison_view(config: Dict):
    graph = config["graph"]
    start = config["start"]
    goal = config["goal"]
    speed = config["speed"]
    title = config["title"]
    heuristic_type = config.get("heuristic_type", "euclidean")
    
    st.header(f"Algorithm Comparison: {title}")
    st.markdown("Compare A* and Greedy Best-First Search side by side")
    
    state_key = f"comparison_{title}_{start}_{goal}_{heuristic_type}"
    
    if state_key not in st.session_state:
        st.session_state[state_key] = init_comparison_state(graph, start, goal, heuristic_type)
    
    comp_data = st.session_state[state_key]
    astar_states: List[SearchState] = comp_data["astar_states"]
    gbfs_states: List[SearchState] = comp_data["gbfs_states"]
    astar_idx = comp_data["astar_idx"]
    gbfs_idx = comp_data["gbfs_idx"]
    
    max_steps = max(len(astar_states), len(gbfs_states))
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        reset_clicked = st.button("Reset", key=f"comp_reset_{state_key}")
    
    with col2:
        prev_clicked = st.button("Previous", key=f"comp_prev_{state_key}")
    
    with col3:
        can_step = astar_idx < len(astar_states) - 1 or gbfs_idx < len(gbfs_states) - 1
        next_clicked = st.button("Next Step", disabled=not can_step, key=f"comp_next_{state_key}")
    
    with col4:
        skip_clicked = st.button("Skip to End", key=f"comp_skip_{state_key}")
    
    if reset_clicked:
        st.session_state[state_key] = init_comparison_state(graph, start, goal)
        st.rerun()
    
    if prev_clicked:
        st.session_state[state_key]["astar_idx"] = max(0, astar_idx - 1)
        st.session_state[state_key]["gbfs_idx"] = max(0, gbfs_idx - 1)
        st.rerun()
    
    if next_clicked and can_step:
        if astar_idx < len(astar_states) - 1:
            st.session_state[state_key]["astar_idx"] = astar_idx + 1
        if gbfs_idx < len(gbfs_states) - 1:
            st.session_state[state_key]["gbfs_idx"] = gbfs_idx + 1
        st.rerun()
    
    if skip_clicked:
        st.session_state[state_key]["astar_idx"] = len(astar_states) - 1
        st.session_state[state_key]["gbfs_idx"] = len(gbfs_states) - 1
        st.rerun()
    
    left_col, right_col = st.columns(2)
    
    with left_col:
        st.subheader("A* Search")
        astar_state = astar_states[astar_idx]
        
        st.markdown(f"**Step {astar_idx + 1} / {len(astar_states)}**")
        
        fig = render_graph(
            graph, start, goal,
            current_node=astar_state.current_node,
            open_list=[n.name for n in astar_state.open_list],
            closed_list=astar_state.closed_list,
            path=astar_state.path,
            figsize=(6, 5)
        )
        st.pyplot(fig)
        
        st.info(astar_state.message)
        
        if astar_state.is_complete and astar_state.found_goal:
            st.success(f"Path: {' -> '.join(astar_state.path)}")
            st.metric("Path Cost", f"{astar_state.path_cost:.2f}")
            st.metric("Nodes Expanded", len(astar_state.closed_list))
    
    with right_col:
        st.subheader("Greedy Best-First Search")
        gbfs_state = gbfs_states[gbfs_idx]
        
        st.markdown(f"**Step {gbfs_idx + 1} / {len(gbfs_states)}**")
        
        fig = render_graph(
            graph, start, goal,
            current_node=gbfs_state.current_node,
            open_list=[n.name for n in gbfs_state.open_list],
            closed_list=gbfs_state.closed_list,
            path=gbfs_state.path,
            figsize=(6, 5)
        )
        st.pyplot(fig)
        
        st.info(gbfs_state.message)
        
        if gbfs_state.is_complete and gbfs_state.found_goal:
            st.success(f"Path: {' -> '.join(gbfs_state.path)}")
            st.metric("Path Cost", f"{gbfs_state.path_cost:.2f}")
            st.metric("Nodes Expanded", len(gbfs_state.closed_list))
    
    if astar_state.is_complete and gbfs_state.is_complete:
        st.markdown("---")
        st.subheader("Comparison Summary")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Metric**")
            st.write("Path Cost")
            st.write("Nodes Expanded")
            st.write("Path Length")
            st.write("Optimal?")
        
        with col2:
            st.markdown("**A***")
            st.write(f"{astar_state.path_cost:.2f}")
            st.write(len(astar_state.closed_list))
            st.write(len(astar_state.path))
            st.write("Yes (guaranteed)")
        
        with col3:
            st.markdown("**GBFS**")
            st.write(f"{gbfs_state.path_cost:.2f}")
            st.write(len(gbfs_state.closed_list))
            st.write(len(gbfs_state.path))
            
            if gbfs_state.path_cost > astar_state.path_cost:
                st.write("No (suboptimal)")
            elif gbfs_state.path_cost == astar_state.path_cost:
                st.write("Same as A*")
            else:
                st.write("Yes (by chance)")
        
        if gbfs_state.path_cost > astar_state.path_cost:
            diff = gbfs_state.path_cost - astar_state.path_cost
            pct = (diff / astar_state.path_cost) * 100
            st.warning(f"GBFS found a path that is {diff:.2f} ({pct:.1f}%) more expensive than optimal.")
        elif gbfs_state.path_cost == astar_state.path_cost:
            st.success("Both algorithms found paths with the same cost.")
        
        if len(gbfs_state.closed_list) < len(astar_state.closed_list):
            saved = len(astar_state.closed_list) - len(gbfs_state.closed_list)
            st.info(f"GBFS expanded {saved} fewer nodes than A*, but may not find optimal path.")
        
        st.markdown("---")
        render_comparison_export_button(
            graph, start, goal, title, heuristic_type,
            astar_states, gbfs_states, state_key
        )

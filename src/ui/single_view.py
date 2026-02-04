import streamlit as st
import time
from typing import Dict, List
from src.core import Graph
from src.algorithms import AStarSearch, GBFSSearch, SearchState
from src.visualization import render_graph, render_step_info, render_export_button
from src.visualization.step_display import render_calculation_details


def init_search_state(graph: Graph, start: str, goal: str, algorithm: str, heuristic_type: str = "euclidean"):
    if algorithm == "A*":
        searcher = AStarSearch(graph, start, goal, heuristic_type)
    else:
        searcher = GBFSSearch(graph, start, goal, heuristic_type)
    
    generator = searcher.search()
    states = list(generator)
    
    return {
        "states": states,
        "current_idx": 0,
        "algorithm_name": searcher.name,
        "heuristic_type": heuristic_type
    }


def render_single_view(config: Dict):
    graph = config["graph"]
    start = config["start"]
    goal = config["goal"]
    speed = config["speed"]
    title = config["title"]
    heuristic_type = config.get("heuristic_type", "euclidean")
    
    st.header(f"Graph: {title}")
    
    algorithm = st.radio(
        "Select Algorithm",
        ["A*", "Greedy Best-First Search"],
        horizontal=True,
        key="single_algorithm"
    )
    
    state_key = f"single_{algorithm}_{title}_{start}_{goal}_{heuristic_type}"
    
    if state_key not in st.session_state:
        st.session_state[state_key] = init_search_state(graph, start, goal, algorithm, heuristic_type)
    
    search_data = st.session_state[state_key]
    states: List[SearchState] = search_data["states"]
    current_idx = search_data["current_idx"]
    algorithm_name = search_data["algorithm_name"]
    
    col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1])
    
    with col1:
        reset_clicked = st.button("Reset", key=f"reset_{state_key}")
    
    with col2:
        prev_clicked = st.button("Previous", disabled=current_idx <= 0, key=f"prev_{state_key}")
    
    with col3:
        next_clicked = st.button("Next Step", disabled=current_idx >= len(states) - 1, key=f"next_{state_key}")
    
    with col4:
        skip_clicked = st.button("Skip to End", key=f"skip_{state_key}")
    
    with col5:
        auto_play = st.button("Auto Play", disabled=current_idx >= len(states) - 1, key=f"auto_{state_key}")
    
    if reset_clicked:
        st.session_state[state_key] = init_search_state(graph, start, goal, algorithm)
        st.rerun()
    
    if prev_clicked and current_idx > 0:
        st.session_state[state_key]["current_idx"] = current_idx - 1
        st.rerun()
    
    if next_clicked and current_idx < len(states) - 1:
        st.session_state[state_key]["current_idx"] = current_idx + 1
        st.rerun()
    
    if skip_clicked:
        st.session_state[state_key]["current_idx"] = len(states) - 1
        st.rerun()
    
    if auto_play:
        progress_bar = st.progress(current_idx / (len(states) - 1))
        placeholder = st.empty()
        
        for i in range(current_idx, len(states)):
            search_data["current_idx"] = i
            progress_bar.progress(i / (len(states) - 1))
            
            with placeholder.container():
                state = states[i]
                fig = render_graph(
                    graph, start, goal,
                    current_node=state.current_node,
                    open_list=[n.name for n in state.open_list],
                    closed_list=state.closed_list,
                    path=state.path
                )
                st.pyplot(fig)
                render_step_info(state, algorithm_name)
            
            time.sleep(speed / 1000)
        
        st.rerun()
    
    current_state = states[current_idx]
    
    st.markdown(f"**Progress: {current_idx + 1} / {len(states)} steps**")
    
    fig = render_graph(
        graph, start, goal,
        current_node=current_state.current_node,
        open_list=[n.name for n in current_state.open_list],
        closed_list=current_state.closed_list,
        path=current_state.path
    )
    st.pyplot(fig)
    
    render_step_info(current_state, algorithm_name)
    render_calculation_details(current_state, algorithm_name, graph, goal, heuristic_type)
    
    st.markdown("---")
    render_export_button(graph, start, goal, title, algorithm_name, heuristic_type, states, state_key)

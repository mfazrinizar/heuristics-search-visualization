import streamlit as st
from typing import Optional
from src.algorithms.base import SearchState


def render_step_info(state: SearchState, algorithm_name: str):
    st.markdown(f"### Step {state.step}")
    st.info(state.message)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Open List (Frontier)")
        if state.open_list:
            open_data = []
            for node_info in state.open_list:
                open_data.append({
                    "Node": node_info.name,
                    "g(n)": f"{node_info.g:.2f}",
                    "h(n)": f"{node_info.h:.2f}",
                    "f(n)": f"{node_info.f:.2f}",
                    "Parent": node_info.parent or "-"
                })
            st.dataframe(open_data, use_container_width=True, hide_index=True)
        else:
            st.write("Empty")
    
    with col2:
        st.markdown("#### Closed List (Explored)")
        if state.closed_list:
            closed_data = []
            for i, node_name in enumerate(state.closed_list, 1):
                g_val = state.g_scores.get(node_name, 0)
                h_val = state.h_scores.get(node_name, 0)
                f_val = state.f_scores.get(node_name, 0)
                closed_data.append({
                    "Order": i,
                    "Node": node_name,
                    "g(n)": f"{g_val:.2f}",
                    "h(n)": f"{h_val:.2f}",
                    "f(n)": f"{f_val:.2f}"
                })
            st.dataframe(closed_data, use_container_width=True, hide_index=True)
        else:
            st.write("Empty")
    
    if state.path:
        st.markdown("#### Current Path")
        path_str = " -> ".join(state.path)
        st.success(f"{path_str} (Cost: {state.path_cost:.2f})")
    
    if state.is_complete:
        if state.found_goal:
            st.success(f"Path found with total cost: {state.path_cost:.2f}")
        else:
            st.error("No path found!")


def render_calculation_details(state: SearchState, algorithm_name: str, graph=None, goal: str = None, heuristic_type: str = "euclidean"):
    with st.expander("Calculation Details", expanded=True):
        if state.is_complete and state.found_goal:
            st.markdown("**Search Complete**")
            st.markdown(f"Final path cost (sum of edge weights): **{state.path_cost:.2f}**")
            if "A*" in algorithm_name:
                st.markdown("A* guarantees this is the optimal (minimum cost) path.")
            else:
                st.markdown("GBFS does not guarantee optimality - a shorter path may exist.")
        elif state.current_node and state.current_node in state.g_scores:
            g = state.g_scores[state.current_node]
            h = state.h_scores.get(state.current_node, 0)
            f = state.f_scores.get(state.current_node, 0)
            
            st.markdown(f"**Expanding Node: {state.current_node}**")
            
            if "A*" in algorithm_name:
                st.markdown("**A* Priority Calculation:**")
                st.latex(r"f(n) = g(n) + h(n)")
                st.latex(f"f({state.current_node}) = {g:.2f} + {h:.2f} = {f:.2f}")
            else:
                st.markdown("**GBFS Priority Calculation:**")
                st.latex(r"\text{priority} = h(n)")
                st.latex(f"\\text{{priority}}({state.current_node}) = {h:.2f}")
            
            st.markdown("---")
            st.markdown("**g(n) Calculation (Path Cost):**")
            st.markdown(f"g({state.current_node}) = {g:.2f} (sum of edge weights from start)")
            
            st.markdown("---")
            heuristic_label = "Euclidean" if heuristic_type == "euclidean" else "Manhattan"
            st.markdown(f"**h(n) Calculation (Heuristic - {heuristic_label} Distance):**")
            if graph and goal:
                current = graph.get_node(state.current_node)
                goal_node = graph.get_node(goal)
                if current and goal_node:
                    if heuristic_type == "manhattan":
                        st.latex(r"h(n) = |x_n - x_{goal}| + |y_n - y_{goal}|")
                        st.markdown(f"**Coordinates:**")
                        st.markdown(f"- Node {state.current_node}: ({current.x:.2f}, {current.y:.2f})")
                        st.markdown(f"- Goal {goal}: ({goal_node.x:.2f}, {goal_node.y:.2f})")
                        dx = abs(current.x - goal_node.x)
                        dy = abs(current.y - goal_node.y)
                        st.latex(f"h({state.current_node}) = |{current.x:.2f} - {goal_node.x:.2f}| + |{current.y:.2f} - {goal_node.y:.2f}|")
                        st.latex(f"h({state.current_node}) = {dx:.2f} + {dy:.2f} = {h:.2f}")
                    else:
                        st.latex(r"h(n) = \sqrt{(x_n - x_{goal})^2 + (y_n - y_{goal})^2}")
                        st.markdown(f"**Coordinates:**")
                        st.markdown(f"- Node {state.current_node}: ({current.x:.2f}, {current.y:.2f})")
                        st.markdown(f"- Goal {goal}: ({goal_node.x:.2f}, {goal_node.y:.2f})")
                        st.latex(f"h({state.current_node}) = \\sqrt{{({current.x:.2f} - {goal_node.x:.2f})^2 + ({current.y:.2f} - {goal_node.y:.2f})^2}}")
                        dx = current.x - goal_node.x
                        dy = current.y - goal_node.y
                        st.latex(f"h({state.current_node}) = \\sqrt{{{dx:.2f}^2 + {dy:.2f}^2}} = \\sqrt{{{dx**2:.2f} + {dy**2:.2f}}} = {h:.2f}")
            else:
                st.markdown(f"h({state.current_node}) = {h:.2f} ({heuristic_label.lower()} distance to goal)")
            
            if "A*" not in algorithm_name:
                st.markdown("---")
                st.warning("GBFS uses only h(n) for priority, ignoring g(n). This may lead to suboptimal paths.")

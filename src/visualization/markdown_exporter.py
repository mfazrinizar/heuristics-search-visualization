import streamlit as st
from typing import List, Dict
from src.algorithms.base import SearchState
from src.core import Graph


def generate_search_markdown(
    graph: Graph,
    start: str,
    goal: str,
    title: str,
    algorithm_name: str,
    heuristic_type: str,
    states: List[SearchState]
) -> str:
    lines = []
    
    lines.append(f"# {title} - {algorithm_name} Search Results")
    lines.append("")
    lines.append(f"**Start Node:** {start}")
    lines.append(f"**Goal Node:** {goal}")
    lines.append(f"**Heuristic Type:** {heuristic_type.capitalize()} Distance")
    lines.append(f"**Total Steps:** {len(states)}")
    lines.append("")
    
    lines.append("## Graph Information")
    lines.append("")
    lines.append("### Nodes")
    lines.append("| Node | X | Y |")
    lines.append("|------|---|---|")
    for node in graph.get_all_nodes():
        lines.append(f"| {node.name} | {node.x:.2f} | {node.y:.2f} |")
    lines.append("")
    
    lines.append("### Edges")
    lines.append("| From | To | Weight |")
    lines.append("|------|----|---------")
    for from_n, to_n, weight in graph.get_all_edges():
        lines.append(f"| {from_n} | {to_n} | {weight:.2f} |")
    lines.append("")
    
    lines.append("---")
    lines.append("")
    lines.append("## Step-by-Step Execution")
    lines.append("")
    
    for state in states:
        lines.append(f"### Step {state.step}")
        lines.append("")
        lines.append(f"**Message:** {state.message}")
        lines.append("")
        
        if state.current_node and state.current_node in state.g_scores:
            g = state.g_scores[state.current_node]
            h = state.h_scores.get(state.current_node, 0)
            f = state.f_scores.get(state.current_node, 0)
            
            lines.append(f"**Current Node:** {state.current_node}")
            lines.append("")
            lines.append("#### Calculations")
            lines.append("")
            
            current = graph.get_node(state.current_node)
            goal_node = graph.get_node(goal)
            
            lines.append(f"- **g({state.current_node})** = {g:.2f} (path cost from start)")
            
            if current and goal_node:
                if heuristic_type == "manhattan":
                    dx = abs(current.x - goal_node.x)
                    dy = abs(current.y - goal_node.y)
                    lines.append(f"- **h({state.current_node})** = |{current.x:.2f} - {goal_node.x:.2f}| + |{current.y:.2f} - {goal_node.y:.2f}| = {dx:.2f} + {dy:.2f} = {h:.2f}")
                else:
                    dx = current.x - goal_node.x
                    dy = current.y - goal_node.y
                    lines.append(f"- **h({state.current_node})** = sqrt(({current.x:.2f} - {goal_node.x:.2f})^2 + ({current.y:.2f} - {goal_node.y:.2f})^2) = sqrt({dx**2:.2f} + {dy**2:.2f}) = {h:.2f}")
            else:
                lines.append(f"- **h({state.current_node})** = {h:.2f}")
            
            if "A*" in algorithm_name or "Astar" in algorithm_name.lower():
                lines.append(f"- **f({state.current_node})** = g({state.current_node}) + h({state.current_node}) = {g:.2f} + {h:.2f} = {f:.2f}")
            else:
                lines.append(f"- **priority({state.current_node})** = h({state.current_node}) = {h:.2f}")
            lines.append("")
        
        if state.open_list:
            lines.append("#### Open List (Frontier)")
            lines.append("| Node | g(n) | h(n) | f(n) | Parent |")
            lines.append("|------|------|------|------|--------|")
            for node_info in state.open_list:
                parent = node_info.parent if node_info.parent else "-"
                lines.append(f"| {node_info.name} | {node_info.g:.2f} | {node_info.h:.2f} | {node_info.f:.2f} | {parent} |")
            lines.append("")
        
        if state.closed_list:
            lines.append("#### Closed List (Explored)")
            lines.append("| Order | Node | g(n) | h(n) | f(n) |")
            lines.append("|-------|------|------|------|------|")
            for i, node_name in enumerate(state.closed_list, 1):
                g_val = state.g_scores.get(node_name, 0)
                h_val = state.h_scores.get(node_name, 0)
                f_val = state.f_scores.get(node_name, 0)
                lines.append(f"| {i} | {node_name} | {g_val:.2f} | {h_val:.2f} | {f_val:.2f} |")
            lines.append("")
        
        if state.path:
            path_str = " -> ".join(state.path)
            lines.append(f"**Current Path:** {path_str} (Cost: {state.path_cost:.2f})")
            lines.append("")
        
        if state.is_complete:
            if state.found_goal:
                lines.append(f"**GOAL REACHED!** Path found with total cost: {state.path_cost:.2f}")
            else:
                lines.append("**SEARCH COMPLETE:** No path found!")
            lines.append("")
        
        lines.append("---")
        lines.append("")
    
    final_state = states[-1] if states else None
    if final_state:
        lines.append("## Summary")
        lines.append("")
        lines.append(f"- **Algorithm:** {algorithm_name}")
        lines.append(f"- **Heuristic:** {heuristic_type.capitalize()} Distance")
        lines.append(f"- **Path Found:** {'Yes' if final_state.found_goal else 'No'}")
        if final_state.found_goal:
            lines.append(f"- **Final Path:** {' -> '.join(final_state.path)}")
            lines.append(f"- **Total Cost:** {final_state.path_cost:.2f}")
            lines.append(f"- **Nodes Expanded:** {len(final_state.closed_list)}")
        lines.append("")
    
    return "\n".join(lines)


def generate_comparison_markdown(
    graph: Graph,
    start: str,
    goal: str,
    title: str,
    heuristic_type: str,
    astar_states: List[SearchState],
    gbfs_states: List[SearchState]
) -> str:
    lines = []
    
    lines.append(f"# {title} - Algorithm Comparison")
    lines.append("")
    lines.append(f"**Start Node:** {start}")
    lines.append(f"**Goal Node:** {goal}")
    lines.append(f"**Heuristic Type:** {heuristic_type.capitalize()} Distance")
    lines.append("")
    
    lines.append("## Graph Information")
    lines.append("")
    lines.append("### Nodes")
    lines.append("| Node | X | Y |")
    lines.append("|------|---|---|")
    for node in graph.get_all_nodes():
        lines.append(f"| {node.name} | {node.x:.2f} | {node.y:.2f} |")
    lines.append("")
    
    lines.append("### Edges")
    lines.append("| From | To | Weight |")
    lines.append("|------|----|---------")
    for from_n, to_n, weight in graph.get_all_edges():
        lines.append(f"| {from_n} | {to_n} | {weight:.2f} |")
    lines.append("")
    
    lines.append("---")
    lines.append("")
    
    lines.append("## A* Search")
    lines.append("")
    astar_content = generate_search_markdown(graph, start, goal, title, "A*", heuristic_type, astar_states)
    astar_section = astar_content.split("## Step-by-Step Execution")[1] if "## Step-by-Step Execution" in astar_content else ""
    lines.append(astar_section)
    
    lines.append("---")
    lines.append("")
    
    lines.append("## Greedy Best-First Search")
    lines.append("")
    gbfs_content = generate_search_markdown(graph, start, goal, title, "Greedy Best-First Search", heuristic_type, gbfs_states)
    gbfs_section = gbfs_content.split("## Step-by-Step Execution")[1] if "## Step-by-Step Execution" in gbfs_content else ""
    lines.append(gbfs_section)
    
    lines.append("---")
    lines.append("")
    
    lines.append("## Comparison Summary")
    lines.append("")
    
    astar_final = astar_states[-1] if astar_states else None
    gbfs_final = gbfs_states[-1] if gbfs_states else None
    
    lines.append("| Metric | A* | GBFS |")
    lines.append("|--------|-----|------|")
    
    if astar_final and gbfs_final:
        lines.append(f"| Path Found | {'Yes' if astar_final.found_goal else 'No'} | {'Yes' if gbfs_final.found_goal else 'No'} |")
        if astar_final.found_goal:
            gbfs_path = ' -> '.join(gbfs_final.path) if gbfs_final.found_goal else 'N/A'
            gbfs_cost = f"{gbfs_final.path_cost:.2f}" if gbfs_final.found_goal else 'N/A'
            lines.append(f"| Path | {' -> '.join(astar_final.path)} | {gbfs_path} |")
            lines.append(f"| Path Cost | {astar_final.path_cost:.2f} | {gbfs_cost} |")
        lines.append(f"| Nodes Expanded | {len(astar_final.closed_list)} | {len(gbfs_final.closed_list)} |")
        lines.append(f"| Total Steps | {len(astar_states)} | {len(gbfs_states)} |")
        optimal_status = 'Same as A*' if (gbfs_final.found_goal and astar_final.path_cost == gbfs_final.path_cost) else 'No'
        lines.append(f"| Optimal | Yes (guaranteed) | {optimal_status} |")
    
    lines.append("")
    
    return "\n".join(lines)


def render_export_button(
    graph: Graph,
    start: str,
    goal: str,
    title: str,
    algorithm_name: str,
    heuristic_type: str,
    states: List[SearchState],
    key_prefix: str = ""
):
    markdown_content = generate_search_markdown(
        graph, start, goal, title, algorithm_name, heuristic_type, states
    )
    
    filename = f"{title.replace(' ', '_')}_{algorithm_name.replace(' ', '_')}_{heuristic_type}.md"
    
    st.download_button(
        label="Export to Markdown",
        data=markdown_content,
        file_name=filename,
        mime="text/markdown",
        key=f"{key_prefix}export_md"
    )


def render_comparison_export_button(
    graph: Graph,
    start: str,
    goal: str,
    title: str,
    heuristic_type: str,
    astar_states: List[SearchState],
    gbfs_states: List[SearchState],
    key_prefix: str = ""
):
    markdown_content = generate_comparison_markdown(
        graph, start, goal, title, heuristic_type, astar_states, gbfs_states
    )
    
    filename = f"{title.replace(' ', '_')}_Comparison_{heuristic_type}.md"
    
    st.download_button(
        label="Export Comparison to Markdown",
        data=markdown_content,
        file_name=filename,
        mime="text/markdown",
        key=f"{key_prefix}export_comparison_md"
    )

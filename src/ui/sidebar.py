import streamlit as st
from typing import Dict, Tuple, Optional
from src.core import Graph
from src.examples import create_simple_graph, create_romania_map, create_delivery_graph


def parse_custom_graph(nodes_text: str, edges_text: str) -> Tuple[Optional[Graph], str]:
    try:
        graph = Graph()
        
        for line in nodes_text.strip().split('\n'):
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) != 3:
                return None, f"Invalid node format: {line}. Expected: name,x,y"
            name = parts[0].strip()
            x = float(parts[1].strip())
            y = float(parts[2].strip())
            graph.add_node(name, x, y)
        
        for line in edges_text.strip().split('\n'):
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) != 3:
                return None, f"Invalid edge format: {line}. Expected: from,to,weight"
            from_name = parts[0].strip()
            to_name = parts[1].strip()
            weight = float(parts[2].strip())
            graph.add_edge(from_name, to_name, weight)
        
        if len(graph.nodes) < 2:
            return None, "Graph must have at least 2 nodes"
        
        return graph, ""
    except Exception as e:
        return None, str(e)


def render_sidebar() -> Dict:
    st.sidebar.title("Heuristics Search")
    st.sidebar.markdown("---")
    
    graph_option = st.sidebar.selectbox(
        "Select Graph",
        ["Simple Graph", "Romania Map", "Delivery Route (Case Study)", "Custom Input"]
    )
    
    if graph_option == "Simple Graph":
        graph, default_start, default_goal, title = create_simple_graph()
    elif graph_option == "Romania Map":
        graph, default_start, default_goal, title = create_romania_map()
    elif graph_option == "Delivery Route (Case Study)":
        graph, default_start, default_goal, title = create_delivery_graph()
    else:
        st.sidebar.markdown("#### Define Nodes")
        st.sidebar.caption("Format: name,x,y (one per line)")
        nodes_text = st.sidebar.text_area(
            "Nodes",
            "A,0,0\nB,1,2\nC,2,0\nD,3,2\nE,4,1",
            height=120,
            label_visibility="collapsed"
        )
        
        st.sidebar.markdown("#### Define Edges")
        st.sidebar.caption("Format: from,to,weight (one per line)")
        edges_text = st.sidebar.text_area(
            "Edges",
            "A,B,3\nA,C,4\nB,C,1\nB,D,5\nC,D,2\nC,E,6\nD,E,1",
            height=120,
            label_visibility="collapsed"
        )
        
        graph, error = parse_custom_graph(nodes_text, edges_text)
        if error:
            st.sidebar.error(error)
            graph, default_start, default_goal, title = create_simple_graph()
        else:
            default_start = list(graph.nodes.keys())[0]
            default_goal = list(graph.nodes.keys())[-1]
            title = "Custom Graph"
    
    st.sidebar.markdown("---")
    node_names = graph.get_all_node_names()
    
    start_idx = node_names.index(default_start) if default_start in node_names else 0
    goal_idx = node_names.index(default_goal) if default_goal in node_names else len(node_names) - 1
    
    start = st.sidebar.selectbox("Start Node", node_names, index=start_idx)
    goal = st.sidebar.selectbox("Goal Node", node_names, index=goal_idx)
    
    if start == goal:
        st.sidebar.warning("Start and Goal should be different")
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("#### Step Control")
    
    speed = st.sidebar.slider("Auto-play Speed (ms)", 100, 2000, 500, 100)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("#### Heuristic Function")
    
    heuristic_type = st.sidebar.radio(
        "Distance Metric",
        ["Euclidean", "Manhattan"],
        horizontal=True,
        help="Euclidean: straight-line distance. Manhattan: grid-based distance (sum of |dx| + |dy|)"
    )
    
    return {
        "graph": graph,
        "start": start,
        "goal": goal,
        "title": title,
        "speed": speed,
        "heuristic_type": heuristic_type.lower()
    }

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from typing import List, Optional, Set
from src.core import Graph


def render_graph(
    graph: Graph,
    start: str,
    goal: str,
    current_node: Optional[str] = None,
    open_list: Optional[List[str]] = None,
    closed_list: Optional[List[str]] = None,
    path: Optional[List[str]] = None,
    figsize: tuple = (10, 8)
):
    open_list = open_list or []
    closed_list = closed_list or []
    path = path or []
    path_set = set(path)
    
    fig, ax = plt.subplots(figsize=figsize)
    
    for from_name, to_name, weight in graph.get_all_edges():
        from_node = graph.get_node(from_name)
        to_node = graph.get_node(to_name)
        
        is_path_edge = False
        for i in range(len(path) - 1):
            if (path[i] == from_name and path[i+1] == to_name) or \
               (path[i] == to_name and path[i+1] == from_name):
                is_path_edge = True
                break
        
        edge_color = '#2ecc71' if is_path_edge else '#bdc3c7'
        edge_width = 3 if is_path_edge else 1.5
        
        ax.plot(
            [from_node.x, to_node.x],
            [from_node.y, to_node.y],
            color=edge_color,
            linewidth=edge_width,
            zorder=1
        )
        
        mid_x = (from_node.x + to_node.x) / 2
        mid_y = (from_node.y + to_node.y) / 2
        ax.annotate(
            f'{weight:.0f}',
            (mid_x, mid_y),
            fontsize=8,
            ha='center',
            va='center',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='none', alpha=0.7)
        )
    
    for node in graph.get_all_nodes():
        if node.name == start:
            color = '#27ae60'
        elif node.name == goal:
            color = '#e74c3c'
        elif node.name == current_node:
            color = '#f39c12'
        elif node.name in open_list:
            color = '#3498db'
        elif node.name in closed_list:
            color = '#95a5a6'
        else:
            color = '#ecf0f1'
        
        circle = plt.Circle(
            (node.x, node.y),
            0.3,
            color=color,
            ec='#2c3e50',
            linewidth=2,
            zorder=2
        )
        ax.add_patch(circle)
        
        ax.annotate(
            node.name,
            (node.x, node.y),
            fontsize=9,
            ha='center',
            va='center',
            fontweight='bold',
            zorder=3
        )
    
    legend_elements = [
        mpatches.Patch(color='#27ae60', label='Start'),
        mpatches.Patch(color='#e74c3c', label='Goal'),
        mpatches.Patch(color='#f39c12', label='Current'),
        mpatches.Patch(color='#3498db', label='Open List'),
        mpatches.Patch(color='#95a5a6', label='Closed List'),
    ]
    ax.legend(handles=legend_elements, loc='upper left', framealpha=0.9)
    
    ax.set_aspect('equal')
    ax.margins(0.15)
    ax.axis('off')
    
    plt.tight_layout()
    return fig

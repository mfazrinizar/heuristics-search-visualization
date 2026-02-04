from src.core import Graph


def create_delivery_graph() -> tuple:
    graph = Graph()
    
    locations = {
        "Warehouse": (0, 5),
        "DC-North": (2, 8),
        "DC-East": (6, 5),
        "DC-South": (3, 1),
        "Drop-A": (1, 6),
        "Drop-B": (4, 9),
        "Drop-C": (7, 7),
        "Drop-D": (8, 4),
        "Drop-E": (5, 2),
        "Drop-F": (2, 3),
    }
    
    for name, (x, y) in locations.items():
        graph.add_node(name, x, y)
    
    routes = [
        ("Warehouse", "DC-North", 15),
        ("Warehouse", "Drop-A", 8),
        ("Warehouse", "Drop-F", 12),
        ("DC-North", "Drop-A", 10),
        ("DC-North", "Drop-B", 12),
        ("Drop-A", "Drop-B", 18),
        ("Drop-B", "Drop-C", 14),
        ("Drop-B", "DC-East", 20),
        ("DC-East", "Drop-C", 10),
        ("DC-East", "Drop-D", 8),
        ("Drop-C", "Drop-D", 15),
        ("Drop-D", "Drop-E", 12),
        ("DC-East", "Drop-E", 15),
        ("Drop-E", "DC-South", 10),
        ("Drop-E", "Drop-F", 14),
        ("DC-South", "Drop-F", 8),
        ("Warehouse", "DC-South", 20),
        ("DC-South", "DC-East", 18),
    ]
    
    for from_loc, to_loc, time in routes:
        graph.add_edge(from_loc, to_loc, time)
    
    return graph, "Warehouse", "Drop-D", "Delivery Route Optimization"

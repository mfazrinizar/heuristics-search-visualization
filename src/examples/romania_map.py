from src.core import Graph


def create_romania_map() -> tuple:
    graph = Graph()
    
    cities = {
        "Arad": (91, 492), "Bucharest": (400, 327), "Craiova": (253, 288),
        "Drobeta": (165, 299), "Eforie": (562, 293), "Fagaras": (305, 449),
        "Giurgiu": (375, 270), "Hirsova": (534, 350), "Iasi": (473, 506),
        "Lugoj": (165, 379), "Mehadia": (168, 339), "Neamt": (406, 537),
        "Oradea": (131, 571), "Pitesti": (320, 368), "Rimnicu Vilcea": (233, 410),
        "Sibiu": (207, 457), "Timisoara": (94, 410), "Urziceni": (456, 350),
        "Vaslui": (509, 444), "Zerind": (108, 531)
    }
    
    for city, (x, y) in cities.items():
        graph.add_node(city, x / 50, y / 50)
    
    edges = [
        ("Arad", "Zerind", 75), ("Arad", "Sibiu", 140), ("Arad", "Timisoara", 118),
        ("Zerind", "Oradea", 71), ("Oradea", "Sibiu", 151), ("Timisoara", "Lugoj", 111),
        ("Lugoj", "Mehadia", 70), ("Mehadia", "Drobeta", 75), ("Drobeta", "Craiova", 120),
        ("Craiova", "Rimnicu Vilcea", 146), ("Craiova", "Pitesti", 138),
        ("Rimnicu Vilcea", "Sibiu", 80), ("Rimnicu Vilcea", "Pitesti", 97),
        ("Sibiu", "Fagaras", 99), ("Fagaras", "Bucharest", 211),
        ("Pitesti", "Bucharest", 101), ("Bucharest", "Giurgiu", 90),
        ("Bucharest", "Urziceni", 85), ("Urziceni", "Hirsova", 98),
        ("Hirsova", "Eforie", 86), ("Urziceni", "Vaslui", 142),
        ("Vaslui", "Iasi", 92), ("Iasi", "Neamt", 87)
    ]
    
    for from_city, to_city, distance in edges:
        graph.add_edge(from_city, to_city, distance)
    
    return graph, "Arad", "Bucharest", "Romania Map (Arad to Bucharest)"

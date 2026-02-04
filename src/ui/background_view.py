import streamlit as st


def render_background_view():
    st.header("Background: Heuristic Search Algorithms")
    
    st.markdown("""
    Heuristic search algorithms are informed search strategies that use problem-specific 
    knowledge (heuristics) to guide the search toward the goal more efficiently than 
    uninformed search methods like BFS or DFS.
    """)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("A* Search Algorithm")
        
        st.markdown("""
        A* is an optimal and complete search algorithm that combines:
        - **g(n)**: Actual cost from start to current node
        - **h(n)**: Heuristic estimate from current node to goal
        
        **Evaluation Function:**
        """)
        
        st.latex(r"f(n) = g(n) + h(n)")
        
        st.markdown("""
        **Properties:**
        - **Complete**: Always finds a solution if one exists
        - **Optimal**: Finds the least-cost path (with admissible heuristic)
        - **Admissible Heuristic**: Never overestimates the actual cost
        
        **Pseudocode:**
        ```
        function A*(start, goal):
            openSet = {start}
            g[start] = 0
            f[start] = h(start)
            
            while openSet is not empty:
                current = node in openSet with lowest f
                
                if current == goal:
                    return reconstruct_path()
                
                remove current from openSet
                add current to closedSet
                
                for each neighbor of current:
                    tentative_g = g[current] + cost(current, neighbor)
                    
                    if tentative_g < g[neighbor]:
                        parent[neighbor] = current
                        g[neighbor] = tentative_g
                        f[neighbor] = g[neighbor] + h(neighbor)
                        add neighbor to openSet
            
            return failure
        ```
        """)
    
    with col2:
        st.subheader("Greedy Best-First Search")
        
        st.markdown("""
        GBFS expands the node that appears closest to the goal according to the heuristic.
        
        **Evaluation Function:**
        """)
        
        st.latex(r"f(n) = h(n)")
        
        st.markdown("""
        **Properties:**
        - **Complete**: Yes (in finite spaces with cycle detection)
        - **Optimal**: No - ignores path cost
        - **Fast**: Often reaches goal quickly
        
        **Pseudocode:**
        ```
        function GBFS(start, goal):
            openSet = {start}
            
            while openSet is not empty:
                current = node in openSet with lowest h
                
                if current == goal:
                    return reconstruct_path()
                
                remove current from openSet
                add current to closedSet
                
                for each neighbor of current:
                    if neighbor not in closedSet:
                        parent[neighbor] = current
                        add neighbor to openSet
            
            return failure
        ```
        """)
    
    st.markdown("---")
    st.subheader("Key Differences")
    
    comparison_data = {
        "Aspect": ["Evaluation Function", "Optimality", "Completeness", "Time Complexity", "Space Complexity", "Use Case"],
        "A*": [
            "f(n) = g(n) + h(n)",
            "Yes (with admissible h)",
            "Yes",
            "O(b^d) worst case",
            "O(b^d) - stores all nodes",
            "When optimal path is required"
        ],
        "GBFS": [
            "f(n) = h(n)",
            "No",
            "Yes (with cycle detection)",
            "O(b^m) worst case",
            "O(b^m)",
            "When speed matters more than optimality"
        ]
    }
    
    st.table(comparison_data)
    
    st.markdown("---")
    st.subheader("Common Heuristics")
    
    st.markdown("""
    **For Grid-Based Pathfinding:**
    
    1. **Euclidean Distance** (used in this visualization):
    """)
    st.latex(r"h(n) = \sqrt{(x_n - x_{goal})^2 + (y_n - y_{goal})^2}")
    
    st.markdown("""
    2. **Manhattan Distance** (for 4-directional movement):
    """)
    st.latex(r"h(n) = |x_n - x_{goal}| + |y_n - y_{goal}|")
    
    st.markdown("""
    3. **Diagonal Distance** (for 8-directional movement):
    """)
    st.latex(r"h(n) = max(|x_n - x_{goal}|, |y_n - y_{goal}|)")
    
    st.markdown("---")
    st.subheader("When to Use Each Algorithm")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Use A* when:**
        - You need the optimal (shortest/cheapest) path
        - Memory is not severely constrained
        - The problem has a good admissible heuristic
        - Examples: GPS navigation, game AI pathfinding
        """)
    
    with col2:
        st.markdown("""
        **Use GBFS when:**
        - Speed is more important than optimality
        - The heuristic is very accurate
        - Memory is limited
        - Examples: Puzzle solving, quick approximations
        """)

import heapq
from typing import Dict, Generator, List, Optional, Tuple
from .base import SearchAlgorithm, SearchState, NodeInfo
from src.core import Graph


class AStarSearch(SearchAlgorithm):
    @property
    def name(self) -> str:
        return "A* Search"
    
    def search(self) -> Generator[SearchState, None, None]:
        open_heap: List[Tuple[float, str]] = []
        open_set = {self.start}
        closed_set = set()
        
        g_scores: Dict[str, float] = {self.start: 0}
        h_scores: Dict[str, float] = {self.start: self.graph.heuristic(self.start, self.goal, self.heuristic_type)}
        f_scores: Dict[str, float] = {self.start: h_scores[self.start]}
        parent_map: Dict[str, Optional[str]] = {self.start: None}
        
        heapq.heappush(open_heap, (f_scores[self.start], self.start))
        step = 0
        
        yield SearchState(
            step=step,
            current_node=None,
            open_list=self.get_open_list_info(open_heap, g_scores, h_scores, f_scores, parent_map),
            closed_list=list(closed_set),
            g_scores=dict(g_scores),
            h_scores=dict(h_scores),
            f_scores=dict(f_scores),
            parent_map=dict(parent_map),
            path=[],
            path_cost=0,
            is_complete=False,
            found_goal=False,
            message=f"Initial state: Added {self.start} to open list with f={f_scores[self.start]:.2f}"
        )
        
        while open_heap:
            step += 1
            current_f, current = heapq.heappop(open_heap)
            
            if current in closed_set:
                continue
                
            open_set.discard(current)
            
            if current == self.goal:
                path, cost = self.reconstruct_path(parent_map, current)
                yield SearchState(
                    step=step,
                    current_node=current,
                    open_list=self.get_open_list_info(open_heap, g_scores, h_scores, f_scores, parent_map),
                    closed_list=list(closed_set),
                    g_scores=dict(g_scores),
                    h_scores=dict(h_scores),
                    f_scores=dict(f_scores),
                    parent_map=dict(parent_map),
                    path=path,
                    path_cost=cost,
                    is_complete=True,
                    found_goal=True,
                    message=f"Goal {self.goal} reached! Path cost: {cost:.2f}"
                )
                return
            
            closed_set.add(current)
            
            neighbors_added = []
            for neighbor, edge_cost in self.graph.get_neighbors(current):
                if neighbor in closed_set:
                    continue
                
                tentative_g = g_scores[current] + edge_cost
                
                if neighbor not in g_scores or tentative_g < g_scores[neighbor]:
                    parent_map[neighbor] = current
                    g_scores[neighbor] = tentative_g
                    h_scores[neighbor] = self.graph.heuristic(neighbor, self.goal, self.heuristic_type)
                    f_scores[neighbor] = tentative_g + h_scores[neighbor]
                    
                    if neighbor not in open_set:
                        heapq.heappush(open_heap, (f_scores[neighbor], neighbor))
                        open_set.add(neighbor)
                        neighbors_added.append(f"{neighbor}(f={f_scores[neighbor]:.2f})")
            
            path, cost = self.reconstruct_path(parent_map, current)
            msg = f"Expanded {current}: g={g_scores[current]:.2f}, h={h_scores[current]:.2f}, f={f_scores[current]:.2f}"
            if neighbors_added:
                msg += f". Added: {', '.join(neighbors_added)}"
            
            yield SearchState(
                step=step,
                current_node=current,
                open_list=self.get_open_list_info(open_heap, g_scores, h_scores, f_scores, parent_map),
                closed_list=list(closed_set),
                g_scores=dict(g_scores),
                h_scores=dict(h_scores),
                f_scores=dict(f_scores),
                parent_map=dict(parent_map),
                path=path,
                path_cost=cost,
                is_complete=False,
                found_goal=False,
                message=msg
            )
        
        yield SearchState(
            step=step + 1,
            current_node=None,
            open_list=[],
            closed_list=list(closed_set),
            g_scores=dict(g_scores),
            h_scores=dict(h_scores),
            f_scores=dict(f_scores),
            parent_map=dict(parent_map),
            path=[],
            path_cost=0,
            is_complete=True,
            found_goal=False,
            message=f"No path found from {self.start} to {self.goal}"
        )

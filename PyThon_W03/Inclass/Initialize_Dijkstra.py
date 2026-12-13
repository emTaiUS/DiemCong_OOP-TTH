

def initialize_dijkstra(graph, start):
    dist={u:float("inf") for u in graph}
    dist[start]=0
    parent={u:None for u in graph}
    visited=set()
    return (dist,parent,visited)

graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}
start = 'A'
print(initialize_dijkstra(graph, start))

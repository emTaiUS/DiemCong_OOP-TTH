
def get_sorted_edges(graph):
    edges=[]
    for u in graph:
        for v,w in graph[u].items():
            if (u,v,w) not in edges and (v,u,w) not in edges:
                edges.append((u,v,w))

    edges.sort(key = lambda e: (e[2],e[0],e[1]))
    return edges


graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6}, 'C': {'A': 2, 'B': 1, 'E': 8}, 'D': {'B': 5, 'E': 3}, 'E': {'B': 6, 'C': 8, 'D': 3}}
print(get_sorted_edges(graph))
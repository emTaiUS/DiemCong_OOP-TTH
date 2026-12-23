
def select_min_edge(graph, visited):

    best=None
    for u in graph:
        if u in visited:
            for v,w in graph[u].items():
                if v not in visited and (best is None or (w,u,v)<best):
                    best=(w,u,v)

    if best == None:
        return None

    return (best[1],best[2],best[0])


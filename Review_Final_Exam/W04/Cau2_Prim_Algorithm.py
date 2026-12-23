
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



def prim(graph, start):
    visited=set()
    visited.add(start)
    total_weight=0
    edges=[]

    while len(edges)<len(graph)-1:
        best=select_min_edge(graph,visited)
        if best is None :
            return (float("inf"),[])
        
        edges.append(best)
        visited.add(best[1])
        total_weight+=best[2]

    return (total_weight,edges)

graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6}, 'C': {'A': 2, 'B': 1, 'E': 8}, 'D': {'B': 5, 'E': 3}, 'E': {'B': 6, 'C': 8, 'D': 3}}
start = 'A'
print(prim(graph, start))
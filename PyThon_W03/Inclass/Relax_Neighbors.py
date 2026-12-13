def relax_edge(distance, parent, u, v, weight):
    if(distance[u]+weight < distance[v]):
        distance[v]=distance[u]+weight
        parent[v]=u
        return True
    return False

def relax_neighbors(graph, distance, parent, visited, u):
    cnt=0
    for v in graph[u]:
        if v not in visited:
            if relax_edge(distance,parent,u,v,graph[u][v]):
                cnt+=1
    return cnt

graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}
distance = {'A': 0, 'B': float("inf"), 'C': float("inf"), 'D': float("inf")}
parent = {'A': None, 'B': None, 'C': None, 'D': None}
visited = {'A'}
u = 'A'
print((relax_neighbors(graph, distance, parent, visited, u), distance, parent))
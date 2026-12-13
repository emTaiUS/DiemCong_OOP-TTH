def select_min_vertex(distance, visited):

    temp =[u for u in distance if u not in visited]

    if not temp:
        return None

    temp.sort()
    res=temp[0]

    for u in temp:
        if(distance[u]<distance[res]):
            res=u

    if(distance[res]==float("inf")): return None

    return res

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


def dijkstra_step(graph, distance, parent, visited):
    u=select_min_vertex(distance,visited)
    if(u == None): return None
    visited.add(u)
    relax_neighbors(graph,distance,parent,visited,u)
    return u 


graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}
distance = {'A': 0, 'B': float("inf"), 'C': float("inf"), 'D': float("inf")}
parent = {'A': None, 'B': None, 'C': None, 'D': None}
visited = set()
print((dijkstra_step(graph, distance, parent, visited), distance, parent, visited))
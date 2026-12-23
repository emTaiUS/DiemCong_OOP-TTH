def initialize_dijkstra(graph, start):
    dist={u:float("inf") for u in graph}
    dist[start]=0
    par={u:None for u in graph}
    visited=set()
    return (dist,par,visited)


def relax_neighbors(graph, distance, parent, visited, u):
    cnt=0
    for v in graph[u]:
        if v not in visited:
            if distance[v]>distance[u]+graph[u][v]:
                distance[v]=distance[u]+graph[u][v]
                parent[v]=u
                cnt+=1

    return cnt



def select_min_vertex(distance, visited):
    best=None

    for u in sorted(distance):
        if u in visited or distance[u]==float("inf"):
            continue
        if best is None or distance[u]<distance[best]:
            best=u

    return best
        


def dijkstra_step(graph, distance, parent, visited):
    u=select_min_vertex(distance,visited)
    if u is None :
        return None
    relax_neighbors(graph,distance,parent,visited,u)
    visited.add(u)
    return u


def dijkstra(graph, start):
    dist,par,visited=initialize_dijkstra(graph,start)

    while dijkstra_step(graph,dist,par,visited):
        pass

    return (dist,par)


graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}
start = 'A'
print(dijkstra(graph, start))
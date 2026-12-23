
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

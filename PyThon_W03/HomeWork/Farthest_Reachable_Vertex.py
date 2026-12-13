def initialize_dijkstra(graph, start):
    dist={u:float("inf") for u in graph}
    dist[start]=0
    parent={u:None for u in graph}
    visited=set()
    return (dist,parent,visited)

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


def dijkstra(graph, start):
    dist,par,visited=initialize_dijkstra(graph,start)

    while True:
        u=dijkstra_step(graph,dist,par,visited)
        if u is None :
            break

    return (dist,par)


def farthest_reachable_vertex(graph, start):
    dist,par=dijkstra(graph,start)
    res=(None,float("inf"))

    for u,weight in sorted(dist.items()):
        if u == start or weight == float("inf") :
            continue
        if res[0] == None or weight > res[1]:
            res=(u,weight)

    return res

graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}
start = 'A'
print(farthest_reachable_vertex(graph, start))
    
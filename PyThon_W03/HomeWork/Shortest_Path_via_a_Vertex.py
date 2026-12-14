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

def shortest_path_via(graph, start, end, via):
    dist1=dijkstra(graph,start)[0]
    dist2=dijkstra(graph,via)[0]

    if dist1[via] == float("inf") or dist2[end] == float("inf"): 
        return float ("inf")

    return dist1[via]+dist2[end]

graph = {'S': {'A': 2, 'B': 3}, 'A': {'T': 3}, 'B': {'C': 2}, 'C': {'T': 3}, 'T': {}}
g2 = {1: {2: 1}, 2: {1: 1, 3: 4}, 3: {}}

# Test 11: via không thuộc đường ngắn nhất nhưng vẫn phải đi qua, chọn đường dài hơn
print(shortest_path_via(graph, 'S', 'T', 'B'))        # 8 (S -> B -> C -> T)

# Test 12: có nhiều đường qua via, lấy tổng nhỏ nhất
g3 = {'S': {'X': 1, 'Y': 5}, 'X': {'V': 1}, 'Y': {'V': 1}, 'V': {'T': 2}, 'T': {}}
print(shortest_path_via(g3, 'S', 'T', 'V'))           # 4 (S -> X -> V -> T)

# Test 13: via không đến được từ start dù end đến được từ start
print(shortest_path_via({'S': {'T': 1}, 'V': {}, 'T': {}}, 'S', 'T', 'V'))  # inf

# Test 14: đường start -> via -> end gồm nhiều cạnh, nhãn kiểu int
g4 = {1: {2: 2}, 2: {3: 2}, 3: {4: 2}, 4: {}}
print(shortest_path_via(g4, 1, 4, 3))                 # 6 (1 -> 2 -> 3 -> 4)

# Test 15: trọng số 0 trên đường qua via
g5 = {'S': {'M': 0}, 'M': {'T': 0}, 'T': {}}
print(shortest_path_via(g5, 'S', 'T', 'M'))           # 0
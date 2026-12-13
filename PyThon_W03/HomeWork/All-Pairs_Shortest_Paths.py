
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


def all_pairs_shortest_paths(graph):
    res = []

    for u in sorted(graph):
        dist=dijkstra(graph,u)[0]
        temp=[]
        for x in sorted(dist):
            temp.append(dist[x])
        res.append(temp)
    return res

graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}

# Test 1: ví dụ trong đề
print(all_pairs_shortest_paths(graph))
# [[0, 3, 1, 4], [inf, 0, inf, 1], [inf, 2, 0, 3], [inf, inf, inf, 0]]

# Test 2: đồ thị một đỉnh
print(all_pairs_shortest_paths({'X': {}}))
# [[0]]

# Test 3: đồ thị không có cạnh nào, mọi đỉnh chỉ đến được chính nó
print(all_pairs_shortest_paths({1: {}, 2: {}, 3: {}}))
# [[0, inf, inf], [inf, 0, inf], [inf, inf, 0]]

# Test 4: nhãn kiểu int, thứ tự khai báo không theo nhãn
g2 = {3: {1: 2}, 1: {2: 5}, 2: {}}
print(all_pairs_shortest_paths(g2))
# nhãn sắp xếp: [1, 2, 3]
# [[0, 5, inf], [inf, 0, inf], [2, 7, 0]]

# Test 5: trọng số 0
g3 = {1: {2: 0}, 2: {3: 0}, 3: {}}
print(all_pairs_shortest_paths(g3))
# [[0, 0, 0], [inf, 0, 0], [inf, inf, 0]]

# Test 6: có chu trình
g4 = {'A': {'B': 1}, 'B': {'A': 1}}
print(all_pairs_shortest_paths(g4))
# [[0, 1], [1, 0]]
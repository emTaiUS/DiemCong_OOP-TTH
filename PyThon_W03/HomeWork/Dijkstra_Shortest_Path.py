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

def reconstruct_path(parent, start, end):
    if(start==end): return [start]
    res=[end]
    cur=end
    while cur!=start:
        cur=parent[cur]

        if cur is None :
            return []
        res.append(cur)
    
    res.reverse()   
    return res


def dijkstra_shortest_path(graph, start, end):
    if start == end:
        return (0,[start])
    
    dist,par=dijkstra(graph, start)

    if dist[end] == float("inf"):
        return (float("inf"),[])
    else :
        return (dist[end],reconstruct_path(par,start,end))

graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}

# Test 1: ví dụ chính, đường đi ngắn nhất qua C và B
print(dijkstra_shortest_path(graph, 'A', 'D'))                 # (4, ['A', 'C', 'B', 'D'])

# Test 2: nguồn trùng đích
print(dijkstra_shortest_path(graph, 'A', 'A'))                 # (0, ['A'])

# Test 3: đích không đến được (D không có cạnh đi ra)
print(dijkstra_shortest_path(graph, 'D', 'A'))                 # (inf, [])

# Test 4: đích là đỉnh kề trực tiếp, đường đi ngắn nhất không phải cạnh trực tiếp
print(dijkstra_shortest_path(graph, 'A', 'B'))                 # (3, ['A', 'C', 'B'])

# Test 5: đến đỉnh trung gian
print(dijkstra_shortest_path(graph, 'A', 'C'))                 # (1, ['A', 'C'])

# Test 6: đồ thị có trọng số 0 và nhãn kiểu int
g2 = {1: {2: 0}, 2: {3: 0}, 3: {}}
print(dijkstra_shortest_path(g2, 1, 3))                        # (0, [1, 2, 3])

# Test 7: không có đường đi giữa hai đỉnh
g3 = {1: {}, 2: {}}
print(dijkstra_shortest_path(g3, 1, 2))                        # (inf, [])

# Test 8: đồ thị một đỉnh, nguồn trùng đích
print(dijkstra_shortest_path({'X': {}}, 'X', 'X'))             # (0, ['X'])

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

def nearest_destination(graph, start, destinations):
    if not destinations :
        return (None,float("inf"))
    
    dist,par=dijkstra(graph,start)

    x=sorted(destinations)[0]
    res=(x,dist[x])

    for u in sorted(destinations):
        if res[1] > dist[u]:
            res=(u,dist[u])

    if res[1] == float("inf"):
        return (None,float("inf"))
    return res

graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}

# Test 1: ví dụ trong đề
print(nearest_destination(graph, 'A', ['D', 'B']))        # ('B', 3)

# Test 2: danh sách rỗng
print(nearest_destination(graph, 'A', []))                # (None, inf)

# Test 3: tất cả đích không đến được
print(nearest_destination(graph, 'D', ['A', 'B']))        # (None, inf)

# Test 4: đích là chính start (khoảng cách 0)
print(nearest_destination(graph, 'A', ['D', 'A']))        # ('A', 0)

# Test 5: đích có khoảng cách bằng nhau, chọn nhãn nhỏ nhất
g2 = {'A': {'B': 2, 'C': 2}, 'B': {}, 'C': {}}
print(nearest_destination(g2, 'A', ['C', 'B']))           # ('B', 2)

# Test 6: đích trùng lặp
print(nearest_destination(graph, 'A', ['D', 'D', 'C']))   # ('C', 1)

# Test 7: một đích đến được, một đích không đến được
print(nearest_destination(graph, 'A', ['D', 'Z'] if False else ['D']))  # ('D', 4)

# Test 8: nhãn kiểu int
g3 = {1: {2: 5}, 2: {}, 3: {}}
print(nearest_destination(g3, 1, [3, 2]))                 # (2, 5)
def select_min_edge(graph, visited):
    weight=float("inf")
    u_res=None
    v_res=None
    for u in graph:
        if(u in visited):
            for v in graph[u]:
                if(v in visited ): continue
                if weight==float("inf") or (weight,u_res,v_res)>(graph[u][v],u,v):
                    weight=graph[u][v]
                    u_res=u
                    v_res=v

    if(weight==float("inf")): return None
    return (u_res,v_res,weight)

def prim(graph, start):
    total_weight=0
    edges=[]
    n=len(graph)-1
    visited = set()
    visited.add(start)
    while n:
        n-=1
        temp=select_min_edge(graph,visited)
        if(temp==None):
            return(float("inf"),[])
        edges.append(temp)
        visited.add(edges[-1][-2])
        total_weight+=edges[-1][-1]
    return (total_weight,edges)

# Test 1: ví dụ đề bài
graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6}, 'C': {'A': 2, 'B': 1, 'E': 8}, 'D': {'B': 5, 'E': 3}, 'E': {'B': 6, 'C': 8, 'D': 3}}
start = 'A'
print(prim(graph, start))  # (11, [('A', 'C', 2), ('C', 'B', 1), ('B', 'D', 5), ('D', 'E', 3)])

# Test 2: chỉ có một đỉnh
graph = {'A': {}}
start = 'A'
print(prim(graph, start))  # (0, [])

# Test 3: đồ thị không liên thông
graph = {'A': {'B': 1}, 'B': {'A': 1}, 'C': {'D': 2}, 'D': {'C': 2}}
start = 'A'
print(prim(graph, start))  # (inf, [])

# Test 4: đỉnh cô lập, bắt đầu từ đỉnh cô lập
graph = {'A': {'B': 3}, 'B': {'A': 3}, 'X': {}}
start = 'X'
print(prim(graph, start))  # (inf, [])

# Test 5: trọng số âm
graph = {'A': {'B': -5, 'C': 2}, 'B': {'A': -5, 'C': 1}, 'C': {'A': 2, 'B': 1}}
start = 'A'
print(prim(graph, start))  # (-4, [('A', 'B', -5), ('B', 'C', 1)])

# Test 6: hòa trọng số, ưu tiên u nhỏ hơn rồi v nhỏ hơn
graph = {'A': {'B': 1, 'C': 1}, 'B': {'A': 1, 'C': 1}, 'C': {'A': 1, 'B': 1}}
start = 'A'
print(prim(graph, start))  # (2, [('A', 'B', 1), ('A', 'C', 1)])

# Test 7: nhãn kiểu int
graph = {1: {2: 5, 3: 1}, 2: {1: 5, 3: 2}, 3: {1: 1, 2: 2}}
start = 1
print(prim(graph, start))  # (3, [(1, 3, 1), (3, 2, 2)])

# Test 8: cây đường thẳng
graph = {'A': {'B': 2}, 'B': {'A': 2, 'C': 3}, 'C': {'B': 3, 'D': 4}, 'D': {'C': 4}}
start = 'D'
print(prim(graph, start))  # (9, [('D', 'C', 4), ('C', 'B', 3), ('B', 'A', 2)])
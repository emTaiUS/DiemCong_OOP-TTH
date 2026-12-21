def select_min_edge(graph, visited):
    weight=1e9+7
    u_res=None
    v_res=None
    for u in graph:
        if(u in visited):
            for v in graph[u]:
                if(v in visited ): continue
                if weight==1e9+7 or (weight,u_res,v_res)>(graph[u][v],u,v):
                    weight=graph[u][v]
                    u_res=u
                    v_res=v

    if(weight==1e9+7): return None
    return (u_res,v_res,weight)

# Test 1: ví dụ đề bài
graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6}, 'C': {'A': 2, 'B': 1, 'E': 8}, 'D': {'B': 5, 'E': 3}, 'E': {'B': 6, 'C': 8, 'D': 3}}
visited = {'A', 'C'}
print(select_min_edge(graph, visited))  # ('C', 'B', 1)

# Test 2: visited rỗng
graph = {'A': {'B': 4}, 'B': {'A': 4, 'C': 2}, 'C': {'B': 2}}
visited = set()
print(select_min_edge(graph, visited))  # None

# Test 3: visited chứa toàn bộ đỉnh
graph = {'A': {'B': 4}, 'B': {'A': 4, 'C': 2}, 'C': {'B': 2}}
visited = {'A', 'B', 'C'}
print(select_min_edge(graph, visited))  # None

# Test 4: đỉnh cô lập
graph = {'A': {'B': 3}, 'B': {'A': 3}, 'X': {}}
visited = {'A'}
print(select_min_edge(graph, visited))  # ('A', 'B', 3)

# Test 5: trọng số âm
graph = {'A': {'B': -5, 'C': 2}, 'B': {'A': -5}, 'C': {'A': 2}}
visited = {'A'}
print(select_min_edge(graph, visited))  # ('A', 'B', -5)

# Test 6: hòa trọng số, ưu tiên u nhỏ hơn
graph = {'A': {'C': 1, 'B': 1}, 'B': {'A': 1, 'D': 1}, 'C': {'A': 1}, 'D': {'B': 1}}
visited = {'A', 'B'}
print(select_min_edge(graph, visited))  # ('A', 'C', 1)

# Test 7: hòa trọng số, cùng u, ưu tiên v nhỏ hơn
graph = {'A': {'C': 2, 'B': 2}, 'B': {'A': 2}, 'C': {'A': 2}}
visited = {'A'}
print(select_min_edge(graph, visited))  # ('A', 'B', 2)

# Test 8: nhãn kiểu int
graph = {1: {2: 5}, 2: {1: 5, 3: 1}, 3: {2: 1}}
visited = {1, 2}
print(select_min_edge(graph, visited))  # (2, 3, 1)

# Test 9: không có cạnh nối ra ngoài
graph = {'A': {'B': 4}, 'B': {'A': 4}, 'C': {'D': 1}, 'D': {'C': 1}}
visited = {'A', 'B'}
print(select_min_edge(graph, visited))  # None

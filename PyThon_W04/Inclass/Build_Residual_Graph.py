

def build_residual_graph(graph):

    res={u:{} for u in graph}

    for u in graph:
        for v in graph[u]:
            res[u][v]=graph[u][v]

    for u in graph:
        for v in graph[u]:
            if u not in res[v]:
                res[v][u]=0

    return res

# Test 1: ví dụ đề bài
graph = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7}, 'B': {'T': 8}, 'T': {}}
print(build_residual_graph(graph))
# {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7, 'S': 0}, 'B': {'T': 8, 'S': 0, 'A': 0}, 'T': {'A': 0, 'B': 0}}

# Test 2: một đỉnh, không có cạnh
graph = {'A': {}}
print(build_residual_graph(graph))  # {'A': {}}

# Test 3: hai đỉnh, một cạnh một chiều
graph = {'A': {'B': 5}, 'B': {}}
print(build_residual_graph(graph))  # {'A': {'B': 5}, 'B': {'A': 0}}

# Test 4: cạnh đã tồn tại ở cả hai chiều, không được ghi đè
graph = {'A': {'B': 5}, 'B': {'A': 3}}
print(build_residual_graph(graph))  # {'A': {'B': 5}, 'B': {'A': 3}}

# Test 5: sức chứa 0 phải được giữ lại
graph = {'A': {'B': 0}, 'B': {}}
print(build_residual_graph(graph))  # {'A': {'B': 0}, 'B': {'A': 0}}

# Test 6: cạnh ngược đã có sức chứa 0 tường minh, không bị đổi
graph = {'A': {'B': 4}, 'B': {'A': 0}}
print(build_residual_graph(graph))  # {'A': {'B': 4}, 'B': {'A': 0}}

# Test 7: nhãn kiểu int
graph = {1: {2: 7}, 2: {3: 2}, 3: {}}
print(build_residual_graph(graph))  # {1: {2: 7}, 2: {3: 2, 1: 0}, 3: {2: 0}}

# Test 8: đỉnh không có cạnh ra nhưng có cạnh vào
graph = {'S': {'T': 9}, 'T': {}}
print(build_residual_graph(graph))  # {'S': {'T': 9}, 'T': {'S': 0}}

# Test 9: không thay đổi dữ liệu đầu vào
graph = {'S': {'A': 10}, 'A': {'T': 7}, 'T': {}}
snapshot = {'S': {'A': 10}, 'A': {'T': 7}, 'T': {}}
build_residual_graph(graph)
print(graph == snapshot)  # True

# Test 10: dict con không dùng chung với đầu vào
graph = {'S': {'A': 10}, 'A': {}}
result = build_residual_graph(graph)
result['S']['A'] = 99
print(graph['S']['A'])  # 10
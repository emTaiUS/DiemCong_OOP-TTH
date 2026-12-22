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

def find_augmenting_path(residual, source, sink):
    par={source : None}
    visited=set()
    visited.add(source)
    queue=[]
    queue.append(source)
    head=0

    while head<len(queue):
        u=queue[head]
        head+=1
        for v in sorted(residual[u]):
            if(residual[u][v]>0 and v not in visited):
                par[v]=u
                visited.add(v)
                queue.append(v)
                if(sink in visited):
                    break

    if sink not in visited:
        return []

    res=[]
    res.append(sink)
    temp=sink
    while temp!=source:
        res.append(par[temp])
        temp=par[temp]
        
    res.reverse()
    return res

def find_bottleneck(residual, path):
    res=float("inf")

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        res=min(res,residual[u][v])

    return res

def update_residual(residual, path, delta):

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        residual[u][v]-=delta
        residual[v][u]+=delta

    return None

def edmonds_karp(graph, source, sink):
    residual=build_residual_graph(graph)
    max_flow=0
    path=find_augmenting_path(residual,source,sink)
    
    while True:
        if not path:
            break
        delta=find_bottleneck(residual,path)
        update_residual(residual,path,delta)
        max_flow+=delta
        path=find_augmenting_path(residual,source,sink)

    return (max_flow,residual)

# Test 1: ví dụ đề bài
graph = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7}, 'B': {'T': 8}, 'T': {}}
print(edmonds_karp(graph, 'S', 'T')[0])  # 15

# Test 2: không có đường đi ban đầu, trả về 0 và residual ban đầu
graph = {'S': {'A': 0}, 'A': {'T': 5}, 'T': {}}
flow, res = edmonds_karp(graph, 'S', 'T')
print(flow, res)  # 0 {'S': {'A': 0}, 'A': {'T': 5, 'S': 0}, 'T': {'A': 0}}

# Test 3: đường đơn, luồng bằng bottleneck
graph = {'S': {'A': 3}, 'A': {'T': 5}, 'T': {}}
print(edmonds_karp(graph, 'S', 'T')[0])  # 3

# Test 4: hai đường song song
graph = {'S': {'A': 4, 'B': 2}, 'A': {'T': 3}, 'B': {'T': 5}, 'T': {}}
print(edmonds_karp(graph, 'S', 'T')[0])  # 5

# Test 5: cần cạnh ngược để đạt luồng cực đại (kinh điển)
graph = {'S': {'A': 1, 'B': 1}, 'A': {'B': 1, 'T': 0}, 'B': {'T': 1}, 'T': {}}
print(edmonds_karp(graph, 'S', 'T')[0])  # 2

# Test 6: nút cổ chai ở giữa
graph = {'S': {'A': 100, 'B': 100}, 'A': {'C': 1}, 'B': {'C': 1}, 'C': {'T': 100}, 'T': {}}
print(edmonds_karp(graph, 'S', 'T')[0])  # 2

# Test 7: đồ thị có chu trình
graph = {'S': {'A': 5}, 'A': {'B': 4}, 'B': {'A': 3, 'T': 6}, 'T': {}}
print(edmonds_karp(graph, 'S', 'T')[0])  # 4

# Test 8: nhãn kiểu int
graph = {1: {2: 3, 3: 2}, 2: {4: 2}, 3: {4: 3}, 4: {}}
print(edmonds_karp(graph, 1, 4)[0])  # 4

# Test 9: sink không liên thông với source
graph = {'S': {'A': 5}, 'A': {}, 'T': {}}
print(edmonds_karp(graph, 'S', 'T')[0])  # 0

# Test 10: không thay đổi dữ liệu đầu vào
graph = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7}, 'B': {'T': 8}, 'T': {}}
snapshot = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7}, 'B': {'T': 8}, 'T': {}}
edmonds_karp(graph, 'S', 'T')
print(graph == snapshot)  # True



def merge_components(component, u, v):
    if component[u]==component[v]:
        return False
    temp=component[v]
    for x in component:
        if component[x]==temp:
            component[x]=component[u]
    return True

def get_sorted_edges(graph):
    edges=[]
    for u in graph:
        for v,w in graph[u].items():
            if u < v:
                edges.append((u,v,w))

    edges.sort(key= lambda e:(e[2],e[0],e[1]),reverse=False)

    return edges


def kruskal(graph):
    edges=get_sorted_edges(graph)
    component={u:u for u in graph}
    weight=0
    res=[]

    for x in edges:
        if(merge_components(component,x[0],x[1])):
            weight+=x[2]
            res.append((x[0],x[1],x[2]))

    if len(res)!=len(graph)-1:
        return (float("inf"),[])

    return (weight,res)

# Test 1: ví dụ đề bài
graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6}, 'C': {'A': 2, 'B': 1, 'E': 8}, 'D': {'B': 5, 'E': 3}, 'E': {'B': 6, 'C': 8, 'D': 3}}
print(kruskal(graph))  # (11, [('B', 'C', 1), ('A', 'C', 2), ('D', 'E', 3), ('B', 'D', 5)])

# Test 2: chỉ có một đỉnh
graph = {'A': {}}
print(kruskal(graph))  # (0, [])

# Test 3: đồ thị không liên thông
graph = {'A': {'B': 1}, 'B': {'A': 1}, 'C': {'D': 2}, 'D': {'C': 2}}
print(kruskal(graph))  # (inf, [])

# Test 4: đỉnh cô lập
graph = {'A': {'B': 3}, 'B': {'A': 3}, 'X': {}}
print(kruskal(graph))  # (inf, [])

# Test 5: trọng số âm
graph = {'A': {'B': -5, 'C': 2}, 'B': {'A': -5, 'C': 1}, 'C': {'A': 2, 'B': 1}}
print(kruskal(graph))  # (-4, [('A', 'B', -5), ('B', 'C', 1)])

# Test 6: hòa trọng số, xét theo thứ tự u rồi v
graph = {'A': {'B': 1, 'C': 1}, 'B': {'A': 1, 'C': 1}, 'C': {'A': 1, 'B': 1}}
print(kruskal(graph))  # (2, [('A', 'B', 1), ('A', 'C', 1)])

# Test 7: nhãn kiểu int
graph = {1: {2: 5, 3: 1}, 2: {1: 5, 3: 2}, 3: {1: 1, 2: 2}}
print(kruskal(graph))  # (3, [(1, 3, 1), (2, 3, 2)])

# Test 8: cây đường thẳng
graph = {'A': {'B': 2}, 'B': {'A': 2, 'C': 3}, 'C': {'B': 3, 'D': 4}, 'D': {'C': 4}}
print(kruskal(graph))  # (9, [('A', 'B', 2), ('B', 'C', 3), ('C', 'D', 4)])

# Test 9: cạnh nặng tạo chu trình, phải bỏ qua
graph = {'A': {'B': 1, 'C': 10}, 'B': {'A': 1, 'C': 2}, 'C': {'A': 10, 'B': 2}}
print(kruskal(graph))  # (3, [('A', 'B', 1), ('B', 'C', 2)])

# Test 10: không thay đổi dữ liệu đầu vào
graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4}, 'C': {'A': 2}}
snapshot = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4}, 'C': {'A': 2}}
kruskal(graph)
print(graph == snapshot)  # True
    

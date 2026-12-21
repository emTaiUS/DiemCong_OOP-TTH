
def get_sorted_edges(graph):
    edges=[]
    for u in graph:
        for v,w in graph[u].items():
            if (u,v,w) not in edges and (v,u,w) not in edges:
                edges.append((min(u,v),max(u,v),w))

    edges.sort(key= lambda e:(e[2],e[1],e[0]),reverse=False)

    return edges

# Test 1: ví dụ có nhiều cạnh khác trọng số
graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6}, 'C': {'A': 2, 'B': 1, 'E': 8}, 'D': {'B': 5, 'E': 3}, 'E': {'B': 6, 'C': 8, 'D': 3}}
print(get_sorted_edges(graph))
# [('B', 'C', 1), ('A', 'C', 2), ('D', 'E', 3), ('A', 'B', 4), ('B', 'D', 5), ('B', 'E', 6), ('C', 'E', 8)]

# Test 2: đồ thị chỉ có một đỉnh
graph = {'A': {}}
print(get_sorted_edges(graph))  # []

# Test 3: nhiều đỉnh nhưng không có cạnh nào
graph = {'A': {}, 'B': {}, 'C': {}}
print(get_sorted_edges(graph))  # []

# Test 4: trọng số âm
graph = {'A': {'B': -5, 'C': 2}, 'B': {'A': -5}, 'C': {'A': 2}}
print(get_sorted_edges(graph))  # [('A', 'B', -5), ('A', 'C', 2)]

# Test 5: mọi cạnh cùng trọng số, sắp theo u rồi v
graph = {'A': {'B': 1, 'C': 1}, 'B': {'A': 1, 'C': 1}, 'C': {'A': 1, 'B': 1}}
print(get_sorted_edges(graph))  # [('A', 'B', 1), ('A', 'C', 1), ('B', 'C', 1)]

# Test 6: cạnh xuất hiện ở cả hai đầu, chỉ được ghi một lần và u < v
graph = {'C': {'A': 3}, 'A': {'C': 3}}
print(get_sorted_edges(graph))  # [('A', 'C', 3)]

# Test 7: nhãn kiểu int
graph = {1: {2: 5, 3: 1}, 2: {1: 5, 3: 2}, 3: {1: 1, 2: 2}}
print(get_sorted_edges(graph))  # [(1, 3, 1), (2, 3, 2), (1, 2, 5)]

# Test 8: hòa trọng số ở nhiều nhóm, kiểm tra thứ tự tie-break
graph = {'A': {'C': 2}, 'B': {'D': 2}, 'C': {'A': 2}, 'D': {'B': 2}}
print(get_sorted_edges(graph))  # [('A', 'C', 2), ('B', 'D', 2)]

# Test 9: đỉnh có nhãn được nhập không theo thứ tự
graph = {'D': {'A': 1}, 'A': {'D': 1, 'B': 4}, 'B': {'A': 4}}
print(get_sorted_edges(graph))  # [('A', 'D', 1), ('A', 'B', 4)]

# Test 10: không thay đổi dữ liệu đầu vào
graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4}, 'C': {'A': 2}}
snapshot = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4}, 'C': {'A': 2}}
get_sorted_edges(graph)
print(graph == snapshot)  # True
    

def is_hamiltonian_path(graph, path):
    se=set()

    if(len(graph)!=len(path)): return False

    for i in range(len(path)):
        u=path[i]
        if(u in se or u not in graph): return False
        else: se.add(u)

        if(i!=len(path)-1):
            v=path[i+1]
            if(v not in graph[u]): return False
    return True


def is_hamiltonian_cycle(graph, path):
    if(is_hamiltonian_path(graph,path[:-1]) and path[0]==path[-1] and len(graph)>=3 ):
        v=path[-1]
        u=path[-2]
        if(u in graph[v]): return True
    return False



# Test 9: Đồ thị 2 đỉnh (chưa đủ 3 đỉnh) -> False
graph = {'A': ['B'], 'B': ['A']}
print(is_hamiltonian_cycle(graph, ['A', 'B', 'A']))  # False

# Test 10: Đồ thị 3 đỉnh là tam giác, chu trình Hamilton hợp lệ -> True
graph = {1: [2, 3], 2: [1, 3], 3: [1, 2]}
print(is_hamiltonian_cycle(graph, [1, 2, 3, 1]))  # True

# Test 11: Đồ thị đường thẳng 1-2-3 (không có chu trình) -> False
graph = {1: [2], 2: [1, 3], 3: [2]}
print(is_hamiltonian_cycle(graph, [1, 2, 3, 1]))  # False

# Test 12: Đỉnh không thuộc đồ thị -> False
graph = {'A': ['B', 'D'], 'B': ['A', 'C'], 'C': ['B', 'D'], 'D': ['C', 'A']}
path = ['A', 'B', 'C', 'E', 'A']
print(is_hamiltonian_cycle(graph, path))  # False

# Test 13: Độ dài sai (có đỉnh thừa) -> False
graph = {'A': ['B', 'D'], 'B': ['A', 'C'], 'C': ['B', 'D'], 'D': ['C', 'A']}
path = ['A', 'B', 'C', 'D', 'A', 'A']
print(is_hamiltonian_cycle(graph, path))  # False

# Test 14: Nhãn kiểu str, chu trình hợp lệ -> True
graph = {'X': ['Y', 'Z'], 'Y': ['X', 'Z'], 'Z': ['X', 'Y']}
print(is_hamiltonian_cycle(graph, ['X', 'Y', 'Z', 'X']))  # True


def dfs(graph, start):
    visited=[]

    visited.append(start)

    def Try(u):
        for v in sorted(graph[u]):
            if v not in visited:
                visited.append(v)
                Try(v)

    Try(start)

    return visited



def classify_euler_graph(graph):
    odd=even=deg_0=0
    node=None

    for u in graph:
        if len(graph[u])==0:
            deg_0+=1
        elif len(graph[u])%2==1:
            node=u
            odd+=1
        else :
            node=u
            even+=1

    if node is None:
        return 2

    temp=dfs(graph,node)

    if len(temp)!=odd+even:
        return 0

    if odd!=0 and odd !=2:
        return 0
    elif odd==0:
        return 2
    else: return 1

    

# Test 1: ví dụ đề bài. Bậc: A=2, B=2, C=3, D=1 -> 2 đỉnh bậc lẻ (C, D) -> 1
graph = {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['B', 'A', 'D'], 'D': ['C']}
print(classify_euler_graph(graph))  # 1

# Test 2: tam giác, mọi đỉnh bậc 2 -> chu trình Euler -> 2
graph = {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['B', 'A']}
print(classify_euler_graph(graph))  # 2

# Test 3: đường thẳng A-B-C, bậc 1,2,1 -> đường đi Euler mở -> 1
graph = {'A': ['B'], 'B': ['A', 'C'], 'C': ['B']}
print(classify_euler_graph(graph))  # 1

# Test 4: hình sao, bậc 3,1,1,1 -> 4 đỉnh bậc lẻ -> 0
graph = {'A': ['B', 'C', 'D'], 'B': ['A'], 'C': ['A'], 'D': ['A']}
print(classify_euler_graph(graph))  # 0

# Test 5: hai tam giác rời nhau, cùng bậc chẵn nhưng không liên thông -> 0
graph = {
    'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['A', 'B'],
    'D': ['E', 'F'], 'E': ['D', 'F'], 'F': ['D', 'E'],
}
print(classify_euler_graph(graph))  # 0

# Test 6: đồ thị không có cạnh -> quy ước 2
graph = {'A': [], 'B': [], 'C': []}
print(classify_euler_graph(graph))  # 2

# Test 7: đồ thị một đỉnh, không cạnh -> 2
print(classify_euler_graph({'A': []}))  # 2

# Test 8: đỉnh cô lập được bỏ qua khi xét liên thông -> tam giác + đỉnh X không cạnh -> 2
graph = {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['A', 'B'], 'X': []}
print(classify_euler_graph(graph))  # 2

# Test 9: hai đỉnh nối nhau, bậc 1,1 -> đường đi Euler mở -> 1
graph = {'A': ['B'], 'B': ['A']}
print(classify_euler_graph(graph))  # 1

# Test 10: hai khối rời nhau, một khối có đỉnh bậc lẻ -> 0
graph = {'A': ['B'], 'B': ['A'], 'C': ['D', 'E'], 'D': ['C', 'E'], 'E': ['C', 'D']}
print(classify_euler_graph(graph))  # 0

# Test 11: nhãn int, hai vòng nối qua đỉnh chung (bậc 4) -> 2
graph = {1: [2, 3], 2: [1, 3], 3: [1, 2, 4, 5], 4: [3, 5], 5: [3, 4]}
print(classify_euler_graph(graph))  # 2

# Test 12: kiểm tra không thay đổi đầu vào
import copy  # chỉ để kiểm tra bên ngoài, không đưa vào phần nộp
snap = copy.deepcopy(graph)
classify_euler_graph(graph)
print(graph == snap)  # True
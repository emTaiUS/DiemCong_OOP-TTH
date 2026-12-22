

def cut_capacity(graph, S):
    res=0

    for u in S:
        for v in graph[u]:
            if v not in S:
                res+=graph[u][v]
    return res
    

graph = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7}, 'B': {'T': 8}, 'T': {}}

# Test 1: ví dụ đề bài, S = {S} -> 10 + 5 = 15
print(cut_capacity(graph, {'S'}))  # 15

# Test 2: S = {S, A}, T = {B, T}
# Cạnh ra khỏi S: S->B (5), A->B (4), A->T (7) -> 16
print(cut_capacity(graph, {'S', 'A'}))  # 16

# Test 3: S = {S, A, B}, T = {T}
# Cạnh ra khỏi S: A->T (7), B->T (8) -> 15
print(cut_capacity(graph, {'S', 'A', 'B'}))  # 15

# Test 4: cạnh ngược không được tính
# S = {A}, T = {S, B, T}. Cạnh A->B (4), A->T (7) -> 11
# Cạnh S->A (10) đi vào S, không tính
print(cut_capacity(graph, {'A'}))  # 11

# Test 5: cạnh nội bộ không được tính
# S = {S, A, B, T} không phải tập con thực sự, nên dùng S = {S, A}
# Cạnh S->A là nội bộ, không tính; A->B và A->T tính -> ở Test 2 đã có
g_int = {1: {2: 3}, 2: {1: 9, 3: 4}, 3: {}}
print(cut_capacity(g_int, {1, 2}))  # 4 (chỉ 2->3)

# Test 6: có cạnh theo cả hai chiều giữa S và T
# S = {1}, T = {2}. Cạnh 1->2 (5) tính, cạnh 2->1 (7) không tính -> 5
g_both = {1: {2: 5}, 2: {1: 7}}
print(cut_capacity(g_both, {1}))  # 5

# Test 7: sức chứa 0 đóng góp 0
g_zero = {'S': {'T': 0}, 'T': {}}
print(cut_capacity(g_zero, {'S'}))  # 0

# Test 8: đồ thị không có cạnh từ S sang T -> 0
g_none = {'S': {}, 'A': {'T': 6}, 'T': {}}
print(cut_capacity(g_none, {'S'}))  # 0

# Test 9: đồ thị một đỉnh không hợp lệ theo đề (S phải là tập con thực sự),
# nên dùng hai đỉnh: S = {X} -> Y không có cạnh -> 0
g_two = {'X': {'Y': 0}, 'Y': {}}
print(cut_capacity(g_two, {'X'}))  # 0

# Test 10: nhãn kiểu str và int tách biệt, kết quả là số nguyên
g_str = {'s': {'t': 12}, 't': {}}
print(cut_capacity(g_str, {'s'}))  # 12

# Test 11: kiểm tra không thay đổi đầu vào
import copy  # chỉ để kiểm tra bên ngoài, không đưa vào phần nộp
snap = copy.deepcopy(graph)
cut_capacity(graph, {'S', 'A'})
print(graph == snap)  # True
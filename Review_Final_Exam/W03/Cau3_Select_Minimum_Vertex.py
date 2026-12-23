

def select_min_vertex(distance, visited):
    best=None

    for u in sorted(distance):
        if u in visited or distance[u]==float("inf"):
            continue
        if best is None or distance[u]<distance[best]:
            best=u

    return best


# Test 1: chọn đỉnh có khoảng cách nhỏ nhất chưa chốt -> 'C' (1)
d = {'A': 0, 'B': 4, 'C': 1, 'D': float('inf')}
print(select_min_vertex(d, {'A'}))  # C

# Test 2: đỉnh nhỏ nhất đã chốt thì bỏ qua -> 'C' (1) đã chốt, chọn 'B' (4)
print(select_min_vertex(d, {'A', 'C'}))  # B

# Test 3: hòa khoảng cách -> chọn nhãn nhỏ nhất
d3 = {'A': 0, 'B': 2, 'C': 2, 'D': 5}
print(select_min_vertex(d3, {'A'}))  # B

# Test 4: hòa khoảng cách, nhãn int -> chọn 2
d4 = {1: 0, 2: 3, 3: 3}
print(select_min_vertex(d4, {1}))  # 2

# Test 5: mọi đỉnh đã chốt -> None
print(select_min_vertex(d, {'A', 'B', 'C', 'D'}))  # None

# Test 6: còn đỉnh chưa chốt nhưng đều inf -> None
d6 = {'A': 0, 'B': float('inf'), 'C': float('inf')}
print(select_min_vertex(d6, {'A'}))  # None

# Test 7: distance là 0 ở đỉnh chưa chốt -> chọn đỉnh đó
d7 = {'A': 5, 'B': 0}
print(select_min_vertex(d7, set()))  # B

# Test 8: dict rỗng -> None
print(select_min_vertex({}, set()))  # None

# Test 9: không thay đổi đầu vào
import copy  # chỉ để kiểm tra bên ngoài
snap = copy.deepcopy(d)
select_min_vertex(d, {'A'})
print(d == snap)  # True
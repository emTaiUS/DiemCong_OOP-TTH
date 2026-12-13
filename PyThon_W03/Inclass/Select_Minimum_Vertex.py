

def select_min_vertex(distance, visited):

    temp =[u for u in distance if u not in visited]

    if not temp:
        return None

    temp.sort()
    res=temp[0]

    for u in temp:
        if(distance[u]<distance[res]):
            res=u

    if(distance[res]==float("inf")): return None

    return res


# Test 1: chọn đỉnh có khoảng cách nhỏ nhất
print(select_min_vertex({'A': 0, 'B': 4, 'C': 1}, {'A'}))              # C

# Test 2: bỏ qua đỉnh đã chốt, dù khoảng cách nhỏ nhất
print(select_min_vertex({'A': 0, 'B': 4, 'C': 1}, {'A', 'C'}))         # B

# Test 3: tie-break theo nhãn nhỏ nhất
print(select_min_vertex({'A': 2, 'B': 2, 'C': 5}, set()))              # A

# Test 4: tie-break với nhãn kiểu str, nhãn không theo thứ tự chèn
print(select_min_vertex({'C': 3, 'A': 3, 'B': 3}, set()))              # A

# Test 5: bỏ qua đỉnh có khoảng cách inf
print(select_min_vertex({'A': 0, 'B': float('inf'), 'C': 7}, {'A'}))   # C

# Test 6: mọi đỉnh chưa chốt đều inf -> None
print(select_min_vertex({'A': 0, 'B': float('inf')}, {'A'}))           # None

# Test 7: tất cả đã chốt -> None
print(select_min_vertex({'A': 0, 'B': 3}, {'A', 'B'}))                 # None

# Test 8: trọng số 0 vẫn hợp lệ
print(select_min_vertex({'A': 5, 'B': 0, 'C': 2}, set()))              # B

# Test 9: nhãn kiểu int, tie-break chọn nhãn nhỏ nhất
print(select_min_vertex({3: 1, 1: 1, 2: 4}, set()))                    # 1

# Test 10: distance rỗng -> None
print(select_min_vertex({}, set()))                                    # None
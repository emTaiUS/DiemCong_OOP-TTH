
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
        

# Test 1: ví dụ đơn giản, đường ngắn nhất
residual = {'S': {'A': 1, 'B': 1}, 'A': {'T': 1, 'S': 0}, 'B': {'T': 0, 'S': 0}, 'T': {}}
print(find_augmenting_path(residual, 'S', 'T'))  # ['S', 'A', 'T']

# Test 2: không có đường đi (sức chứa dương đều bị chặn)
residual = {'S': {'A': 0}, 'A': {'T': 1, 'S': 0}, 'T': {}}
print(find_augmenting_path(residual, 'S', 'T'))  # []

# Test 3: đường dài hơn, phải đi qua nhiều đỉnh
residual = {'S': {'A': 2}, 'A': {'B': 2, 'S': 0}, 'B': {'T': 2, 'A': 0}, 'T': {'B': 0}}
print(find_augmenting_path(residual, 'S', 'T'))  # ['S', 'A', 'B', 'T']

# Test 4: chọn đường ít cạnh nhất, không chọn đường dài hơn
residual = {'S': {'A': 1, 'B': 1}, 'A': {'B': 1, 'T': 0, 'S': 0}, 'B': {'T': 1, 'A': 0, 'S': 0}, 'T': {}}
print(find_augmenting_path(residual, 'S', 'T'))  # ['S', 'B', 'T']

# Test 5: hòa độ dài, duyệt đỉnh kề theo nhãn tăng dần
residual = {'S': {'A': 1, 'B': 1}, 'A': {'T': 1, 'S': 0}, 'B': {'T': 1, 'S': 0}, 'T': {}}
print(find_augmenting_path(residual, 'S', 'T'))  # ['S', 'A', 'T']

# Test 6: cạnh ngược có sức chứa dương được dùng để tăng luồng
residual = {'S': {'A': 1, 'B': 1}, 'A': {'B': 0, 'C': 0, 'S': 0}, 'B': {'A': 1, 'T': 1, 'S': 0}, 'T': {'B': 0}}
print(find_augmenting_path(residual, 'S', 'T'))  # ['S', 'B', 'T']

# Test 7: source và sink không liên thông
residual = {'S': {}, 'A': {'T': 3}, 'T': {'A': 0}}
print(find_augmenting_path(residual, 'S', 'T'))  # []

# Test 8: nhãn kiểu int
residual = {1: {2: 4, 3: 0}, 2: {4: 4, 1: 0}, 3: {1: 0}, 4: {2: 0}}
print(find_augmenting_path(residual, 1, 4))  # [1, 2, 4]

# Test 9: không thay đổi dữ liệu đầu vào
residual = {'S': {'A': 1}, 'A': {'T': 1, 'S': 0}, 'T': {'A': 0}}
snapshot = {'S': {'A': 1}, 'A': {'T': 1, 'S': 0}, 'T': {'A': 0}}
find_augmenting_path(residual, 'S', 'T')
print(residual == snapshot)  # True
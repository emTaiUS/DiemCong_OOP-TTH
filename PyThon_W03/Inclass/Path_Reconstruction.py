

def reconstruct_path(parent, start, end):
    if(start==end): return [start]
    res=[end]
    cur=end
    while cur!=start:
        cur=parent[cur]

        if cur is None :
            return []
        res.append(cur)
    
    res.reverse()   
    return res


# Test 6: đường đi dài, nhãn kiểu int
print(reconstruct_path({1: None, 2: 1, 3: 2, 4: 3}, 1, 4))                   # [1, 2, 3, 4]

# Test 7: start là đỉnh giữa, end không đi qua start
print(reconstruct_path({'A': None, 'B': 'A', 'C': 'B'}, 'C', 'A'))            # []
                    # []

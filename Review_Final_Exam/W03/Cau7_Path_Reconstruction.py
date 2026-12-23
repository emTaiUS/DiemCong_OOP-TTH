

def reconstruct_path(parent, start, end):
    if start==end:
        return [start]
    res=[]
    temp=end
    while temp!=start :
        res.append(temp)
        temp=parent[temp]
        if temp == None:
            return []
    
    res.append(start)
    res.reverse()
    
    return res

parent = {'A': None, 'B': 'A', 'C': 'B', 'D': 'C'}
start = 'A'
end = 'D'
print(reconstruct_path(parent, start, end))
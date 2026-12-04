

def is_euler_path(graph, path):
     
    check=set()
    for u in graph:
        for v in graph[u]:
            x=min(u,v)
            y=max(u,v)
            check.add((x,y))

    if(len(path)==0 ): return False 
    if(len(path)==1 and len(check) == 0 ):
        if(path[0] in graph) : return True
        else: return False

    for i in range(len(path)-1):
        x,y=path[i],path[i+1]
        if (x,y) in check:
            check.discard((x,y))
        elif (y,x) in check:
            check.discard((y,x))
        else : return False

    if(len(check)!=0): return False
    return True



# Test 14: Kiểu nhãn str -> True
graph = {'X': ['Y'], 'Y': ['X', 'Z'], 'Z': ['Y']}
print(is_euler_path(graph, ['X', 'Y', 'Z']))  # True
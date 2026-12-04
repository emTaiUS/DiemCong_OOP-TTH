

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



def is_euler_circuit(graph, path):
    first=path[0]
    last=path[-1]
    if(first!=last): return False
    else:
        if(is_euler_path(graph,path)): return True
        else: return False


graph = {'A':[],'B':[]}
path = ['A']
print(is_euler_circuit(graph, path))
def dfs(graph, start):
    visited = {x:0 for x in graph}
    res = []
    visited[start]=1
    def Try(u):
        res.append(u)
        for v in sorted(graph[u]):
            if not visited[v]:
                visited[v]=1
                Try(v)
    Try(start)
    return res


def is_connected(graph):

    res=dfs(graph,next(iter(graph)))
    
    return len(res)==len(graph)


def classify_euler_graph(graph):
    odd=even=deg_0=0
    for x in graph:
        if(len(graph[x])%2==1): odd+=1
        elif(len(graph[x])==0) : deg_0 +=1
        else : even+=1

    temp=[]
    num=0
    for x in graph:
        if(x not in temp):
            num+=1
            temp+=dfs(graph,x)


    if(is_connected(graph) or num-deg_0==1):
        if(odd!=0 and odd!=2): return 0
        elif (odd==0): return 2
        else : return 1
    else:
        if(num==deg_0): return 2
        return 0

graph = {1: [2, 3], 2: [1, 3], 3: [1, 2, 4], 4: [3]}
print(classify_euler_graph(graph))
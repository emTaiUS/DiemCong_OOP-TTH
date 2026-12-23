
def build_residual_graph(graph):
    residual={u:{} for u in graph for v in graph}
    for u in graph:
        for v in graph[u]:
            residual[u][v]=graph[u][v]

    for u in graph:
            for v in graph[u]:
                if  u not in graph[v]:
                    residual[v][u]=0

    return residual

def find_augmenting_path(residual, source, sink):

    par={source:None}
    queue=[source]
    head=0
    visited=set(source)

    while head<len(queue):
        u=queue[head]
        head+=1
        

        for v in sorted(residual[u]):
            if v not in visited and residual[u][v]>0:
                queue.append(v)
                visited.add(v)
                par[v]=u


    if sink not in visited:
        return []
    res=[]
    temp=sink
    while par[temp]!= None:
        res.append(temp)
        temp=par[temp]
    res.append(source)
    res.reverse()
    return res



def find_bottleneck(residual, path):

    best=float("inf")
    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        if residual[u][v]<best:
            best=residual[u][v]

    return best

def update_residual(residual, path, delta):

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        residual[u][v]-=delta
        residual[v][u]+=delta
    return None

def edmonds_karp(graph, source, sink):
    residual=build_residual_graph(graph)
    max_flow=0
    while True:
        path=find_augmenting_path(residual,source,sink)
        if not path :
            break
        delta=find_bottleneck(residual,path)
        update_residual(residual,path,delta)
        max_flow+=delta

    return (max_flow,residual)

graph = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7}, 'B': {'T': 8}, 'T': {}}
source = 'S'
sink = 'T'
print(edmonds_karp(graph, source, sink))
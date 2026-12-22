def build_residual_graph(graph):

    res={u:{} for u in graph}

    for u in graph:
        for v in graph[u]:
            res[u][v]=graph[u][v]

    for u in graph:
        for v in graph[u]:
            if u not in res[v]:
                res[v][u]=0

    return res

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

def find_bottleneck(residual, path):
    res=float("inf")

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        res=min(res,residual[u][v])

    return res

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
    path=find_augmenting_path(residual,source,sink)
    
    while True:
        if not path:
            break
        delta=find_bottleneck(residual,path)
        update_residual(residual,path,delta)
        max_flow+=delta
        path=find_augmenting_path(residual,source,sink)

    return (max_flow,residual)

def residual_reachable(residual, source):
    visited=set()

    def bfs(graph,start):
        head=0
        queue=[]
        queue.append(start)
        visited.add(start)

        while head<len(queue):
            u=queue[head]
            head+=1

            for v in graph[u]:
                if v not in visited and graph[u][v]>0:
                    queue.append(v)
                    visited.add(v)

    bfs(residual,source)
    return visited

def cut_capacity(graph, S):
    res=0

    for u in S:
        for v in graph[u]:
            if v not in S:
                res+=graph[u][v]
    return res

def min_cut(graph, source, sink):

    max_flow,residual=edmonds_karp(graph,source,sink)

    S=residual_reachable(residual,source)

    T={u for u in graph if u not in S}

    capacity=cut_capacity(graph,S)

    return (S,T,capacity)


graph = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7}, 'B': {'T': 8}, 'T': {}}
source = 'S'
sink = 'T'
print(min_cut(graph, source, sink))
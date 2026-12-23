def path_cost(graph, path):
    if not path:
        return float("inf")
    for x in path:
        if x not in graph:
            return float("inf")
    res=0
    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        if v not in graph[u]:
            return float("inf")
        res+=graph[u][v]

    return res
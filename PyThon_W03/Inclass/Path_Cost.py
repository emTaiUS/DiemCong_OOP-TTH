
def path_cost(graph,path):
    if(len(path)==1 and path[0] not in graph) or (len(path)==0):
        return float("inf")
    res=0
    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        if(u not in graph or  v not in graph[u] ):
            return float ("inf")
        res+=graph[u][v]

    return res

graph = {'A': {'B': 4, 'C': 1}, 'B': {'D': 1}, 'C': {'B': 2, 'D': 5}, 'D': {}}
print(path_cost(graph, ['Z', 'A']))


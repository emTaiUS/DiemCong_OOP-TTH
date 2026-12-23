

def is_spanning_tree(graph, edges):
    if len(edges)!=len(graph)-1:
        return False
    
    used=set()
    
    for u,v,w in edges:
        if u not in graph or v not in graph or w != graph[u][v] or v not in graph[u] or (u,v) in used or (v,u) in used:
            return False
        used.add((u,v,w))

    par={u:u for u in graph}

    def Find(x):
        if par[x]==x:
            return x
        else:
            par[x]=Find(par[x])
            return par[x]

    for u,v,w in edges:
        ru=Find(u)
        rv=Find(v)
        if ru==rv:
            return False
        par[ru]=rv

    return True


graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6}, 'C': {'A': 2, 'B': 1, 'E': 8}, 'D': {'B': 5, 'E': 3}, 'E': {'B': 6, 'C': 8, 'D': 3}}
edges = [('C', 'A', 2), ('B', 'C', 1), ('B', 'D', 5), ('D', 'E', 3)]
print(is_spanning_tree(graph, edges))
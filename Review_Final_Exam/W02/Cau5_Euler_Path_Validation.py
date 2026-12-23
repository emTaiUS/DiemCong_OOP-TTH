
def is_euler_path(graph, path):
    if not path :
        return False

    for x in path:
        if x not in graph:
            return False

    total_w=sum(len(graph[u]) for u in graph)
    total_w//=2

    if total_w==0 and len(graph)==1:
        return True

    used=set()
    for i in range (len(path)-1):
        u=path[i]
        v=path[i+1]
        if v not in graph[u] or (u,v) in used or (v,u) in used:
            return False
        used.add((u,v))

    if len(used)==total_w:
        return True

    return False

graph = {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['B', 'A', 'D'], 'D': ['C']}
path = ['C', 'A', 'B', 'C', 'D']
print(is_euler_path(graph, path))



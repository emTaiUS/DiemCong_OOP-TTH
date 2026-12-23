

def is_hamiltonian_cycle(graph, path):
    if not path or len(graph)<3 or path[-1]!=path[0]:
        return False

    for x in path:
        if x not in graph:
            return False
        
    used=set()

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        if v not in graph[u] or v in used :
            return False
        used.add(v)

    if len(used)!= len(graph):
        return False

    return True


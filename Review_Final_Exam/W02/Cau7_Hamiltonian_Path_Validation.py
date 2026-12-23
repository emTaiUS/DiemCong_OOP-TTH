def is_hamiltonian_path(graph, path):
    if not path :
        return False    

    for x in path:
        if x not in graph :
            return False


    used=set()

    used.add(path[0])

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        if v not in graph[u] or v in used :
            return False
        used.add(v)

    if len(used)!= len(graph):
        return False

    return True


graph = {'A': ['B', 'D'], 'B': ['A', 'C'], 'C': ['B', 'D'], 'D': ['C', 'A']}
path = ['A', 'B', 'C', 'D']
print(is_hamiltonian_path(graph, path))
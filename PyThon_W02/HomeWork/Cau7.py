

def is_hamiltonian_path(graph, path):
    se=set()

    if(len(graph)!=len(path)): return False

    for i in range(len(path)):
        u=path[i]
        if(u in se or u not in graph): return False
        else: se.add(u)

        if(i!=len(path)-1):
            v=path[i+1]
            if(v not in graph[u]): return False
    return True



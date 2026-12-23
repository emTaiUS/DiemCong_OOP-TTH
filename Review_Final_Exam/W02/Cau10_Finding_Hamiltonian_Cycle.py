def find_hamiltonian_cycle(graph, start):
    if len(graph)<3 :
        return []

    path=[]
    path.append(start)
    visited=set()
    visited.add(start)

    def Try():
        if len(path) == len(graph):
            if start in graph[path[-1]]:
                return True
            return False
        for v in graph[path[-1]]:
            if v not in visited:
                visited.add(v)
                path.append(v)
                if Try():
                    return True
                path.pop()
                visited.remove(v)
        return False

    if Try():
        return path+[start]
    return []

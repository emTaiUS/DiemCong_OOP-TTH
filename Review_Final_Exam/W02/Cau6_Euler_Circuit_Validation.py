

def is_euler_circuit(graph, path):
    if  not path or path[0]!=path[-1]:
        return False
    
    total_edges=sum(len(graph[u]) for u in graph)//2
    if total_edges==0 and len(path)==1 and path[0] in graph:
        return True

    for x in path:
        if x not in graph :
            return False

    used=set()

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        if v not in graph[u] or (u,v) in used or (v,u) in used:
            return False
        used.add((u,v))

    if len(used)!=total_edges:
        return False

    return True

graph = {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['B', 'A', 'D', 'E'], 'D': ['C', 'E'], 'E': ['D', 'C']}
path = ['A', 'B', 'C', 'D', 'E', 'C', 'A']
print(is_euler_circuit(graph, path))
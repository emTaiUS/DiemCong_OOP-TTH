


def find_hamiltonian_cycle(graph, start):
    if(len(graph)<3): return []
    m=sum(len(graph[x]) for x in graph)

    if(m>0 and len(graph[start])==0 or m==0): return []

    res=[]
    visited=[]
    visited.append(start)
    res.append(start)

    def Try(u):
        if(len(visited)==len(graph)):
            if start in graph[u]: return True
            else : return False

        for v in graph[u]:
            if v not in visited:
                visited.append(v)
                res.append(v)
                if(Try(v)): return True
                visited.pop()
                res.pop()
        return False
            
    if(Try(start)):
        return res+[start]

    return []


graph = {'A': ['B', 'D'], 'B': ['A', 'C'], 'C': ['B', 'D'], 'D': ['C', 'A']}
start = 'A'
print(find_hamiltonian_cycle(graph, start))

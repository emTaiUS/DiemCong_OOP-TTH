
def dfs(graph, start):
    visited=[]

    visited.append(start)

    def Try(u):
        for v in sorted(graph[u]):
            if v not in visited:
                visited.append(v)
                Try(v)

    Try(start)

    return visited


def is_connected(graph):
    nodes=list(graph)    

    res=dfs(graph,nodes[0])

    if len(res)!=len(graph):
        return False
    return True

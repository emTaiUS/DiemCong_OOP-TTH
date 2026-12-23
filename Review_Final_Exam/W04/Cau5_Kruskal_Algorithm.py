

def get_sorted_edges(graph):
    edges=[]
    for u in graph:
        for v,w in graph[u].items():
            if (u,v,w) not in edges and (v,u,w) not in edges:
                edges.append((u,v,w))

    edges.sort(key = lambda e: (e[2],e[0],e[1]))
    return edges

def merge_components(component, u, v):
    if component[u]==component[v]:
        return False

    for x in component:
        if component[x] == component[v]:
            component[x]=component[u]

    return True


def kruskal(graph):
    edges=get_sorted_edges(graph)
    component={u:u for u in graph}
    weight=0
    res=[]

    for x in edges:
        if(merge_components(component,x[0],x[1])):
            weight+=x[2]
            res.append((x[0],x[1],x[2]))

    if len(res)!=len(graph)-1:
        return (float("inf"),[])

    return (weight,res)

graph = {'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6}, 'C': {'A': 2, 'B': 1, 'E': 8}, 'D': {'B': 5, 'E': 3}, 'E': {'B': 6, 'C': 8, 'D': 3}}
print(kruskal(graph))
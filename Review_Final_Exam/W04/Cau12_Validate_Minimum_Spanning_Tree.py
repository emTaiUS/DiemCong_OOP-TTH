def is_spanning_tree(graph, edges):
    if len(edges)!=len(graph)-1:
        return False
    
    used=set()
    
    for u,v,w in edges:
        if u not in graph or v not in graph or w != graph[u][v] or v not in graph[u] or (u,v,w) in used or (v,u,w) in used:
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
    temp_u=component[u]
    temp_v=component[v]
    for x in component:
        if component[x] == temp_v:
            component[x]=temp_u

    return True


def kruskal(graph):
    n = len(graph)
    component = {node: node for node in graph}
    total_weight = 0
    edges = []

    for u, v, weight in get_sorted_edges(graph):
        if merge_components(component, u, v):
            edges.append((u, v, weight))
            total_weight += weight
            if len(edges) == n - 1:
                break

    if len(edges) != n - 1:
        return (float("inf"), [])
    return (total_weight, edges)

            

def is_minimum_spanning_tree(graph, edges):

    if not is_spanning_tree(graph,edges):
        return False


    total,res=kruskal(graph)
    if total == float("inf") :
        return False
    
    for u,v,w in edges:
        total-=w

    if total==0:
        return True
    return False


print(is_minimum_spanning_tree({'A': {'C': 2, 'B': 2}, 'B': {'A': 2, 'C': -1, 'D': 4}, 'C': {'A': 2, 'B': -1, 'D': 3}, 'D': {'C': 3, 'B': 4}}, [('B', 'C', -1), ('C', 'A', 2), ('C', 'D', 3)]))
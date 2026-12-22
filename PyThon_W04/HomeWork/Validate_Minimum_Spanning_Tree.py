
def is_spanning_tree(graph, edges):
    if len(edges)!=len(graph)-1:
        return False

    se=set()
    se_2=set()

    for x in edges:
        u=x[0]
        v=x[1]
        w=x[2]
        if v not in graph or u not in graph :
            return False
        if v not in graph[u] or u not in graph[v] or w != graph[u][v]:
            return False
        if (u,v,w) not in se and (v,u,w) not in se:
            se_2.add(u)
            se_2.add(v)
            se.add((u,v,w))
        else :
            return False

    if len(se_2)==0 and len(graph)==1:
        return True

    if len(se)!=len(graph)-1 or len(se_2)!=len(graph): return False

    par = {node: node for node in graph}

    def find (x):
        if par[x]==x:
            return x
        else:
            par[x]=find(par[x])
            return par[x]

    for u,v,w in edges:
        r_u=find(u)
        r_v=find(v)
        if r_u==r_v:
            return False
        par[r_v]=r_u

    return True

def merge_components(component, u, v):
    if component[u]==component[v]:
        return False
    temp=component[v]
    for x in component:
        if component[x]==temp:
            component[x]=component[u]
    return True

def get_sorted_edges(graph):
    edges=[]
    for u in graph:
        for v,w in graph[u].items():
            if u < v:
                edges.append((u,v,w))

    edges.sort(key= lambda e:(e[2],e[0],e[1]),reverse=False)

    return edges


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

def is_minimum_spanning_tree(graph, edges):
    if not is_spanning_tree(graph,edges):
        return False

    w_1,res=kruskal(graph)

    w_2=0
    for x in edges:
        w_2+=x[2]

    if w_2 != w_1:
        return False

    return True    

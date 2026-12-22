def select_min_edge(graph, visited):
    weight=float("inf")
    u_res=None
    v_res=None
    for u in graph:
        if(u in visited):
            for v in graph[u]:
                if(v in visited ): continue
                if weight==float("inf") or (weight,u_res,v_res)>(graph[u][v],u,v):
                    weight=graph[u][v]
                    u_res=u
                    v_res=v

    if(weight==float("inf")): return None
    return (u_res,v_res,weight)

def prim(graph, start):
    total_weight=0
    edges=[]
    n=len(graph)-1
    visited = set()
    visited.add(start)
    while n:
        n-=1
        temp=select_min_edge(graph,visited)
        if(temp==None):
            return(float("inf"),[])
        edges.append(temp)
        visited.add(edges[-1][-2])
        total_weight+=edges[-1][-1]
    return (total_weight,edges)


def mst_after_removal(graph, u, v):
    graph_2={u:{} for u in graph}

    for u1 in graph:
        for v1 in graph[u1]:
            graph_2[u1][v1]=graph[u1][v1]

    graph_2[u].pop(v)
    graph_2[v].pop(u)

    w,edges=prim(graph_2,u)

    return w


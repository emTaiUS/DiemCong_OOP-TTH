

def build_weighted_graph(vertices, edges, directed=False):

    res={x:{} for x in vertices}

    for u , v , w in edges:
        res[u][v]=w
        if(not directed):
            res[v][u]=w

    return res

# print (build_weighted_graph(['A', 'B', 'C', 'D'], [('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 7)], directed=True))

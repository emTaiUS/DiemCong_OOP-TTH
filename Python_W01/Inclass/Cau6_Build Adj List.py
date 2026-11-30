


def build_adj_list(vertices, edges):
    if(len(edges)==0) :
        return {}
    res={x :[] for x in vertices}

    for x,y in edges:
        res[x].append(y)
        res[y].append(x)

    for x in res:
        res[x]=sorted(res[x])
    return res

print(build_adj_list([1, 2, 3, 4, 5], [(1, 4), (3, 2), (5, 1), (1, 2), (4, 3)]))
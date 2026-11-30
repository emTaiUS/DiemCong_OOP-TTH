
def build_adj_matrix(vertices, edges):
    n = len(vertices)

    res=[[0]*n for _ in range (n)]

    idx={y:x for x,y in enumerate(vertices)}

    for x,y in edges:
        res[idx[x]][idx[y]]=1
        res[idx[y]][idx[x]]=1

    return res

print(build_adj_matrix(['C', 'A', 'D', 'B'], [('A', 'B'), ('A', 'C'), ('B', 'D')]))


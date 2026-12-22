

def find_bottleneck(residual, path):
    res=float("inf")

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        res=min(res,residual[u][v])

    return res

residual = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7, 'S': 0}, 'B': {'T': 8, 'S': 0, 'A': 0}, 'T': {'A': 0, 'B': 0}}
path = ['S', 'A', 'B', 'T']
print(find_bottleneck(residual, path))
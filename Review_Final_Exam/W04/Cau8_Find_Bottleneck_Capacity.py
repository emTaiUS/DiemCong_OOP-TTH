

def find_bottleneck(residual, path):

    best=float("inf")
    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        if residual[u][v]<best:
            best=residual[u][v]

    return best

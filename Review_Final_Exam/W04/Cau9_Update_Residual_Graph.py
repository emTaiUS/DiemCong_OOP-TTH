

def update_residual(residual, path, delta):

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        residual[u][v]-=delta
        residual[v][u]+=delta
    return None
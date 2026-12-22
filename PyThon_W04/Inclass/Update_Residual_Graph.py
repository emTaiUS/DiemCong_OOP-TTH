

def update_residual(residual, path, delta):

    for i in range(len(path)-1):
        u=path[i]
        v=path[i+1]
        residual[u][v]-=delta
        residual[v][u]+=delta

    return None


residual = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7, 'S': 0}, 'B': {'T': 8, 'S': 0, 'A': 0}, 'T': {'A': 0, 'B': 0}}
path = ['S', 'A', 'T']
delta = 7
print((update_residual(residual, path, delta), residual))
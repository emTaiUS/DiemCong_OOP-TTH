

def relax_edge(distance, parent, u, v, weight):
    if(distance[u]+weight < distance[v]):
        distance[v]=distance[u]+weight
        parent[v]=u
        return True
    return False

distance = {'A': 3, 'B': 10}
parent = {'A': None, 'B': None}
u = 'A'
v = 'B'
weight = 4
print((relax_edge(distance, parent, u, v, weight), distance, parent))
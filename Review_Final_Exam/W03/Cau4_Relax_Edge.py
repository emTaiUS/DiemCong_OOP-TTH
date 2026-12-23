


def relax_edge(distance, parent, u, v, weight):
    if distance[u]+weight < distance[v]:
        distance[v]=distance[u]+weight
        parent[v]=u
        return True

    return False



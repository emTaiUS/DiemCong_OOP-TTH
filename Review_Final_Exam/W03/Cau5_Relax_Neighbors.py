
def relax_neighbors(graph, distance, parent, visited, u):
    cnt=0
    for v in graph[u]:
        if v not in visited:
            if distance[v]>distance[u]+graph[u][v]:
                distance[v]=distance[u]+graph[u][v]
                parent[v]=u
                cnt+=1

    return cnt

        

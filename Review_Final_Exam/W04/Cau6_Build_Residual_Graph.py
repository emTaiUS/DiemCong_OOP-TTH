
def build_residual_graph(graph):
    residual={u:{} for u in graph for v in graph}
    for u in graph:
        for v in graph[u]:
            residual[u][v]=graph[u][v]

    for u in graph:
            for v in graph[u]:
                if  u not in graph[v]:
                    residual[v][u]=0

    return residual

graph = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7}, 'B': {'T': 8}, 'T': {}}
print(build_residual_graph(graph))


def bellman_ford(graph, source):
    # graph: {u: [(v, w), ...]}
    dist = {u: float('inf') for u in graph}
    dist[source] = 0

    # Danh sách tất cả các cạnh
    edges = [(u, v, w) for u in graph for v, w in graph[u]]

    # Relax V-1 lần
    for _ in range(len(graph) - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Kiểm tra chu trình âm
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            raise ValueError("Đồ thị có chu trình âm")

    return dist


def bellman_ford2(graph,src):
    dist={u:10**9 for u in graph}
    dist[src]=0

    edges=[(u,v,w) for u in graph for v,w in graph[u]]

    for i in range(len(graph)-1):
        for u,v,w in edges:
            if(dist[u]!=10**9 and dist[v]>dist[u]+w):
                dist[v]=dist[u]+w

    for u,v,ư in edges:
        if(dist[v]!=10**9 and dist[v]>dist[u]+w):
            print("co chu trinh am ")

    return dist


graph = {
    'A': [('B', 4), ('C', 5)],
    'B': [],
    'C': [('B', -3)]
}
print(bellman_ford2(graph, 'A'))  # {'A': 0, 'B': 2, 'C': 5}



# def floyd_warshall(graph):
#     # graph: {u: [(v, w), ...]}
#     nodes = list(graph.keys())
#     n = len(nodes)
#     idx = {u: i for i, u in enumerate(nodes)}
#     INF = float('inf')

#     dist = [[INF] * n for _ in range(n)]
#     for i in range(n):
#         dist[i][i] = 0
#     for u in graph:
#         for v, w in graph[u]:
#             dist[idx[u]][idx[v]] = w

#     for k in range(n):
#         for i in range(n):
#             for j in range(n):
#                 if dist[i][k] + dist[k][j] < dist[i][j]:
#                     dist[i][j] = dist[i][k] + dist[k][j]

#     # Phát hiện chu trình âm
#     for i in range(n):
#         if dist[i][i] < 0:
#             raise ValueError("Đồ thị có chu trình âm")

#     # Trả về dạng {nguồn: {đích: khoảng cách}}
#     return {nodes[i]: {nodes[j]: dist[i][j] for j in range(n)} for i in range(n)}


# graph = {
#     'A': [('B', 3), ('C', 8)],
#     'B': [('C', 2)],
#     'C': [('A', -1)]
# }
# result = floyd_warshall(graph)
# print(result['A'])  # {'A': 0, 'B': 3, 'C': 5}
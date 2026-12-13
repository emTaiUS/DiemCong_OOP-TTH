def floyd_warshall(graph):
    # graph: {u: [(v, w), ...]}
    nodes = list(graph.keys())
    n = len(nodes)
    idx = {u: i for i, u in enumerate(nodes)}
    INF = float('inf')

    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u in graph:
        for v, w in graph[u]:
            dist[idx[u]][idx[v]] = w

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    # Phát hiện chu trình âm
    for i in range(n):
        if dist[i][i] < 0:
            raise ValueError("Đồ thị có chu trình âm")

    # Trả về dạng {nguồn: {đích: khoảng cách}}
    return {nodes[i]: {nodes[j]: dist[i][j] for j in range(n)} for i in range(n)}

    

graph = {
    'A': [('B', 3), ('C', 8)],
    'B': [('C', 2)],
    'C': [('A', -1)]
}
result = floyd_warshall(graph)
print(result['A'])  # {'A': 0, 'B': 3, 'C': 5}
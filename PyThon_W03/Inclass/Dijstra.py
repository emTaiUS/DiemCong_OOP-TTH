
import heapq

def dijkstra(graph, source):
    # graph: {u: [(v, w), ...]}
    dist = {u:10**9 for u in graph}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # đã có đường ngắn hơn, bỏ qua
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))

    return dist

def dijkstra2(graph,source):
    dist={u:10**9 for u in graph}
    dist[source]=0

    heap=[(0,source)]

    while heap:
        d,u= heapq.heappop(heap)
        if(d>dist[u]): continue

        for v,w in graph[u]:
            if(dist[u]+w<dist[v]):
                dist[v]=dist[u]+w
                heapq.heappush(heap,(dist[v],v))

    return dist

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2)],
    'C': []
}
print(dijkstra2(graph, 'A'))  # {'A': 0, 'B': 1, 'C': 3}

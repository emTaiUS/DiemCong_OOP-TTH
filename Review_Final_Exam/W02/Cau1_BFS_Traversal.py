

def bfs(graph, start):
    res = []
    queue=[]
    queue.append(start)
    res.append(start)
    head=0


    while head<len(queue):
        u=queue[head]
        head+=1
        for v in sorted(graph[u]):
            if v not in res:
                res.append(v)
                queue.append(v)

    return res

graph = {'A': ['C', 'B'], 'B': ['A', 'E', 'D'], 'C': ['A', 'F'], 'D': ['B'], 'E': ['B'], 'F': ['C']}
start = 'A'
print(bfs(graph, start))


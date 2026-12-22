

def residual_reachable(residual, source):
    visited=set()

    def bfs(graph,start):
        head=0
        queue=[]
        queue.append(start)
        visited.add(start)

        while head<len(queue):
            u=queue[head]
            head+=1

            for v in graph[u]:
                if v not in visited and graph[u][v]>0:
                    queue.append(v)
                    visited.add(v)

    bfs(residual,source)
    return visited

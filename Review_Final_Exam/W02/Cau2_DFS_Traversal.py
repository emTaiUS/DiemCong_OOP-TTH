

def dfs(graph, start):
    visited=[]

    visited.append(start)

    def Try(u):
        for v in sorted(graph[u]):
            if v not in visited:
                visited.append(v)
                Try(v)

    Try(start)

    return visited

graph = {'A': ['C', 'B'], 'B': ['A', 'E', 'D'], 'C': ['A', 'F'], 'D': ['B'], 'E': ['B'], 'F': ['C']}
start = 'A'
print(dfs(graph, start))
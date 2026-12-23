


def find_augmenting_path(residual, source, sink):

    par={source:None}
    queue=[source]
    head=0
    visited=set()

    while head<len(queue):
        u=queue[head]
        head+=1
        

        for v in sorted(residual[u]):
            if v not in visited and residual[u][v]>0:
                queue.append(v)
                visited.add(v)
                par[v]=u


    if sink not in visited:
        return []
    res=[]
    temp=sink
    while par[temp]!= None:
        res.append(temp)
        temp=par[temp]
    res.append(source)
    res.reverse()
    return res


residual = {'S': {'A': 10, 'B': 5}, 'A': {'B': 4, 'T': 7, 'S': 0}, 'B': {'T': 8, 'S': 0, 'A': 0}, 'T': {'A': 0, 'B': 0}}
source = 'S'
sink = 'T'
print(find_augmenting_path(residual, source, sink))
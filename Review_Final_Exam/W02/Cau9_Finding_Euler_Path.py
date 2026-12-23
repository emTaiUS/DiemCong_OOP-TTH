
def find_euler_path(graph, start):
    total_weight=sum(len(graph[u]) for u in graph)//2
    if total_weight==0:
        return [start]

    odd=even=deg_0=0
    
    for u in graph:
        if len(graph[u])==0:
            deg_0+=1
        elif len(graph[u])%2==1:
            odd+=1
        else :
            even+=1

    def dfs(graph,start):
        visited=set()
        visited.add(start)
        res=[]
        res.append(start)
        def Try(u):
            for v in sorted(graph[u]):
                if v not in visited:
                    visited.add(v)
                    res.append(v)
                    Try(v)
        Try(start)
        return res
    
    component=dfs(graph,start)

    if len(component) != odd + even or (odd != 2 and odd != 0):
        return []

    if odd == 2 :
        if len(graph[start])%2!=1:
            return []

    st=[]
    st.append(start)

    res=[]
    used=set()

    while st:
        u=st[-1]
        check=1
        for v in graph[u]:
            if (u,v) not in used and (v,u) not in used:
                used.add((u,v))
                st.append(v)
                check=0
                break
        if check:
            res.append(st.pop())

    res.reverse()
    if len(res)!=total_weight+1:
        return []
    return res

    

graph = {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['B', 'A', 'D'], 'D': ['C']}
start = 'C'
print(find_euler_path(graph, start))
    

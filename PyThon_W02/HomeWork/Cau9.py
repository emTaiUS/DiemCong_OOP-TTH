



def find_euler_path(graph, start):
    m=0
    odd=[]
    for x in graph:
        m+=len(graph[x])
        if(len(graph[x])%2==1): odd.append(x)

    if(m==0): return [start]
    if(len(graph[start])==0): return []

    if (len(odd) not in (0,2)): return []
    if(len(odd)==2 and start not in odd ): return []

    temp=[start]

    visited=set(start)
    def Try(graph,u):
        for v in graph[u]:
            if(v not in visited):
                visited.add(v)
                temp.append(v)
                Try(graph,v)

    Try(graph,start)
    if any((len(graph[v])>0 and v not in temp) for v in graph): return []


    st=[start]
    res=[]

    se=set()

    while st:
        u=st[-1]
        check=1
        for v in graph[u]:
            if (u,v) not in se and (v,u) not in se:
                se.add((u,v))
                st.append(v)
                check=0
                break
        if check:
            res.append(st.pop())
    
    res.reverse()
    return res

        
graph = {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['B', 'A', 'D'], 'D': ['C']}
start = 'C'
print(find_euler_path(graph, start))
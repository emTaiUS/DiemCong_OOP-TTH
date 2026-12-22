

def is_spanning_tree(graph, edges):
    if len(edges)!=len(graph)-1:
        return False

    se=set()
    se_2=set()

    for x in edges:
        u=x[0]
        v=x[1]
        w=x[2]
        if v not in graph or u not in graph :
            return False
        if v not in graph[u] or u not in graph[v] or w != graph[u][v]:
            return False
        if (u,v,w) not in se and (v,u,w) not in se:
            se_2.add(u)
            se_2.add(v)
            se.add((u,v,w))
        else :
            return False

    if len(se_2)==0 and len(graph)==1:
        return True

    if len(se)!=len(graph)-1 or len(se_2)!=len(graph): return False

    par = {node: node for node in graph}

    def find (x):
        if par[x]==x:
            return x
        else:
            par[x]=find(par[x])
            return par[x]

    for u,v,w in edges:
        r_u=find(u)
        r_v=find(v)
        if r_u==r_v:
            return False
        par[r_v]=r_u

    return True

graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5, 'E': 6},
    'C': {'A': 2, 'B': 1, 'E': 8},
    'D': {'B': 5, 'E': 3},
    'E': {'B': 6, 'C': 8, 'D': 3},
}
tests = [
    ([('C','A',2), ('B','C',1), ('B','D',5), ('D','E',3)], True),
    ([('C','A',2), ('B','C',1), ('B','D',5)], False),
    ([('A','B',4), ('B','C',1), ('C','A',2), ('B','D',5)], False),
    ([('C','A',2), ('B','C',1), ('B','D',5), ('A','E',3)], False),
    ([('C','A',99), ('B','C',1), ('B','D',5), ('D','E',3)], False),
    ([('A','C',2), ('C','B',1), ('D','B',5), ('E','D',3)], True),
    ([('C','A',2), ('A','C',2), ('B','C',1), ('B','D',5)], False),
    ([('C','A',2), ('B','C',1), ('B','D',5), ('D','D',3)], False),
    ([], False),
]
for edges, expected in tests:
    res = is_spanning_tree(graph, edges)
    print(res, expected, "OK" if res == expected else "SAI")

print(is_spanning_tree({'A': {}}, []))           # True
print(is_spanning_tree({'A': {}}, [('A','A',0)]))# False
print(is_spanning_tree({'A': {}, 'B': {}}, []))  # False
print(is_spanning_tree({'X': {'Y': -3}, 'Y': {'X': -3}}, [('Y','X',-3)]))  # True
print(is_spanning_tree({1: {2: 5, 3: 1}, 2: {1: 5}, 3: {1: 1}}, [(3,1,1),(1,2,5)]))  # True
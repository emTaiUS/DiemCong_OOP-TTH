
def merge_components(component, u, v):
    if component[u]==component[v]:
        return False
    temp=component[v]
    for x in component:
        if component[x]==temp:
            component[x]=component[u]

    return True

component = {'A': 'A', 'B': 'A', 'C': 'C', 'D': 'C'}
u = 'B'
v = 'C'
print((merge_components(component, u, v), component))


def merge_components(component, u, v):
    if component[u]==component[v]:
        return False

    for x in component:
        if component[x] == component[v]:
            component[x]=component[u]

    return True
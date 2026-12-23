

def select_min_vertex(distance, visited):
    best=None

    for u in sorted(distance):
        if u in visited or distance[u]==float("inf"):
            continue
        if best is None or distance[u]<distance[best]:
            best=u

    return best

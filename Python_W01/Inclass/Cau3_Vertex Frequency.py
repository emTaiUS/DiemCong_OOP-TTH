


def vertex_frequency(vertices):
    res={}

    for x in vertices:
        if x in res:
            res[x]+=1
        else:
            res[x]=1

    return res

print(vertex_frequency(['A', 'B', 'A', 'C', 'B', 'A']))
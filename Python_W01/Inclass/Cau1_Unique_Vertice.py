

def unique_vertices(vertices):
    res=[]

    for i in vertices:
        if i not in(res):
            res.append(i)
    return res


print(unique_vertices(['A', 'B', 'A', 'C', 'B']))
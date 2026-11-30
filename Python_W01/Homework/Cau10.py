


def directed_degrees(vertices, edges):
    # if(len(edges)==0) :
    #     return ({},{})
    in_degree={x:0 for x in vertices}
    out_degree={x:0 for x in vertices}


    for u,v in edges:
        out_degree[u]+=1
        in_degree[v]+=1

    return (in_degree,out_degree)

print(directed_degrees([1, 2, 3, 4], []))
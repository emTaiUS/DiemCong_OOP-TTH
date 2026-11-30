

def graph_statistics(graph):
    n=len(graph)
    m=0
    for x in graph:
        m+=len(graph[x])


    degrees={x:len(graph[x]) for x in graph}
    max_degrees=0

    for x in degrees:
        if(degrees[x]>max_degrees):
            max_degrees=degrees[x]

    isolated=[]
    for x in degrees:
        if(degrees[x]==0):
            isolated.append(x)

    leaves=[]

    for x in degrees:
        if(degrees[x]==1):
            leaves.append(x)

    max_degree_vertices=[]
    for x in degrees:
        if(degrees[x]==max_degrees):
            max_degree_vertices.append(x)

    isolated=sorted(isolated)
    leaves=sorted(leaves)
    max_degree_vertices=sorted(max_degree_vertices)

    return (n,int(m/2),degrees,isolated,leaves,max_degree_vertices)

# print(graph_statistics({}))
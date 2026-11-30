def matrix_to_edge_list(vertices, matrix):
    res=[]
    n=len(vertices)
    for i in range(n):
        for j in range(i,n,1):
            if(matrix[i][j]==1):
                res.append((vertices[i],vertices[j]))

    return res

# print(matrix_to_edge_list(['A', 'B', 'C', 'D'], [[0, 1, 1, 0], [1, 0, 0, 1], [1, 0, 0, 1], [0, 1, 1, 0]]))


def unique_vertices(vertices):
    res=[]

    for i in vertices:
        if i not in(res):
            res.append(i)
    return res


def set_operations(A, B):
    res1 =[]
    res2=[]
    res3=[]
    res4=[]

    A=unique_vertices(A)
    B=unique_vertices(B)
    
    res1 =sorted(unique_vertices(A+B))

    for x in res1:
        if (x in A) and (x in B):
            res2.append(x)

    for x in A:
        if x not in B:
            res3.append(x)

    for x in res1:
        if x not in res2:
            res4.append(x)

    res2=sorted(res2)
    res3=sorted(res3)
    res4=sorted(res4)


    return (res1,res2,res3,res4)
    

    

    
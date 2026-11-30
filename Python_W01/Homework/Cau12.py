

class Graph:
    def __init__(self, vertices, edges):

        n=len(vertices)
        self.vertices=vertices.copy()
        self.edge_list=edges.copy()
        self.adj_list={x:[] for x in vertices}
        self.adj_matrix=[[0]*n for _ in range(n)]
        idx={y:x for x,y in enumerate(vertices)}

        for u,v in edges:
            self.adj_list[u].append(v)
            self.adj_list[v].append(u)
            self.adj_matrix[idx[u]][idx[v]]=1
            self.adj_matrix[idx[v]][idx[u]]=1

        for x in self.adj_list:
            self.adj_list[x]=sorted(self.adj_list[x])

    def get_stats(self):
        return (len(self.vertices),len(self.edge_list))

    def get_neighbors(self, v):
        return self.adj_list[v]

    def degree(self, v):
        return len(self.adj_list[v])

    def has_edge(self, u, v):
        idx ={y:x for x,y in enumerate(self.vertices)}
        if(self.adj_matrix[idx[u]][idx[v]]==1):
            return True
        else :
            return False

    def find_isolated_and_leaves(self):
        isolated=[]
        leaves=[]
        for x in self.vertices:
            if(len(self.adj_list[x])==0):
                isolated.append(x)
            elif(len(self.adj_list[x])==1):
                leaves.append(x)

        isolated=sorted(isolated)
        leaves=sorted(leaves)
        return (isolated,leaves)
    
    def is_complete_graph(self):
        n=len(self.vertices)
        for x in self.vertices:
            if(len(self.adj_list[x])!=n-1):
                return False
        return True

# g = Graph([1,2,3,4], [(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)])

# print(g.get_stats())
# print(g.degree(2))
# print(g.get_neighbors(3))
# print(g.find_isolated_and_leaves())
# print(g.is_complete_graph())
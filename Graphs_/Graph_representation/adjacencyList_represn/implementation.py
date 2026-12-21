class list_represn:
    def __init__(self,vertices):
        self.list=[[] for i in range(vertices) ]
    def graph_formn(self,edges,directed=False):
        i=0
        while i<edges:
            v1,v2=[int(x) for x in input('Enter the pair of vertices(separated by space):- ').split()]
            if v1>=0 and v1<len(self.list) and v2>=0 and v2<len(self.list):
                if v2 in self.list[v1]:
                    print('edge already exist!')
                else:
                    self.list[v1].append(v2)
                    if not directed:
                        self.list[v2].append(v1)
                    i+=1
            else:
                print('invalid data!')
    def display_graph(self):
        print('graph representation:- ')
        for i in range(len(self.list)):
            print(i,' ->',self.list[i])

ver,edges=[int(x) for x in input('Enter the no. of vertices and edges respectively(separated by sapce):- ').split()]
graph=list_represn(ver)
graph.graph_formn(edges)
graph.display_graph()

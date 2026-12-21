import sys
sys.path.append(r'C:\Users\aadar\Desktop\aadarsh_work\dsa_Github\graph_\graph_representation')
from listRepresentation import list_represn

class queue():
    def __init__(self):
        self.que=[]
    def enque(self,data):
        self.que.append(data)
    def deque(self):
        return self.que.pop(0)
def BFS(vertices,edges):
    graph=list_represn(vertices)
    graph.graph_formn(edges,True)
    visited=[0 for i in range(vertices)]
    Queue=queue()
    Queue.enque(0)  # taking 0 as source node here
    visited[0]=1
    print('BFS order:- ')
    while Queue.que:
        nodeElement=Queue.deque()
        print('-> ',nodeElement,end='')
        for i in graph.list[nodeElement]:
            if visited[i]==0:
                Queue.enque(i)
                visited[i]=1
       
    print()

ver,edges=[int(x) for x in input('Enter the no. of vertices and edges respectively(separated by sapce):- ').split()]
BFS(ver,edges)

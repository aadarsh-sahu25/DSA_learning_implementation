import sys
sys.path.append(r'C:\Users\aadar\Desktop\aadarsh_work\dsa_Github\graph_\graph_representation')
from listRepresentation import list_represn

def DFS(vertices,graph_list,scc,travers_order=None):
    
    color=['w' for i in range(vertices)]
    if not scc:
        for i in range(vertices):
            if color[i]=='w':
                dfs_visit(color,i,graph_list,scc,travers_order)
    else:
        for i in travers_order:
            if color[i]=='w':
                print('scc:',end=' ')
                dfs_visit(color,i,graph_list,scc,travers_order)
                print()

def dfs_visit(color,i,graph,scc,travers_order):
    color[i]='g'
    if scc:
        print(i,end=' ')
       
    for j in graph[i]:
        if color[j]=='w':
            dfs_visit(color,j,graph,scc,travers_order)
    if not scc:
        travers_order.append(i)    
    color[i]='b'

def main():
    ver,edges=[int(x) for x in input('Enter the no. of vertices and edges(separated by space) respectively:- ').split(' ')]
    graph=list_represn(ver)
    graph.graph_formn(edges,True)
    graph_list=graph.list
    transposeGraph=[[] for i in range(ver)]
    for i in range(ver):
        for j in graph_list[i]:
            transposeGraph[j].append(i)
    travers_order=[]
    DFS(ver,graph_list,False,travers_order)
    travers_order.reverse()
    DFS(ver,transposeGraph,True,travers_order)

if __name__=='__main__':
    main()

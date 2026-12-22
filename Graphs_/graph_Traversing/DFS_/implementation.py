import sys
sys.path.append(r'C:\Users\aadar\Desktop\aadarsh_work\dsa_Github\graph_\graph_representation')
from listRepresentation import list_represn

def DFS(vertices,edges):
    graph=list_represn(vertices)
    graph.graph_formn(edges,True)
    color=['w' for i in range(vertices)]
    disc_time=[0 for i in range(vertices)]
    finish_time=[0 for i in range(vertices)]
    time,dfs_order=[0],[]
    for i in range(vertices):
        if color[i]=='w':
            dfs_visit(color,i,graph,disc_time,finish_time,time,dfs_order)
            
    print('Discovery times:', disc_time)
    print('Finishing times:', finish_time)
    print('dfs traversing order:-')
    print(dfs_order)

def dfs_visit(color,i,graph,disc_time,finish_time,time,dfs_order):
    time[0]+=1
    disc_time[i]=time[0]
    color[i]='g'
    dfs_order.append(i)
    for j in graph.list[i]:
        if color[j]=='w':
            dfs_visit(color,j,graph,disc_time,finish_time,time,dfs_order)
        elif color[j]=='g':
            print('back edge: ',i,'-> ',j)
        else:
            if disc_time[j]>disc_time[i]:
                print('forward edge: ',i,'-> ',j)
            else:
                print('cross edge: ',i,'-> ',j)

    time[0]+=1
    finish_time[i]=time[0] 
    color[i]='b'

ver,edges=[int(x) for x in input('Enter the no. of vertices and edges(separated by space) respectively:- ').split(' ')]
dfs_travers=DFS(ver,edges)

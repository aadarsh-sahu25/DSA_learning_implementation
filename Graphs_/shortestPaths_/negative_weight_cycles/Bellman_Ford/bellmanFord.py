INFINITE=float('inf')
def wtd_graph(vertices,edges,directed=False):
    graph=[[] for i in range(vertices)]
    edge_list=[]
    i=0
    while i<edges:
        v1,v2,wt=[int(x) for x in input('Enter the vetices and weight(separated by space) respectively: ').split(' ')]
        if v1>=0 and v1<vertices and v2>=0 and v2<vertices:
                if any(ver==v2 for ver,wt in graph[v1]):
                    print('edge already exist!')
                else:
                    edge_list.append((v1,v2,wt))
                    graph[v1].append((v2,wt))
                    if not directed:
                        edge_list.append((v2,v1,wt))
                        graph[v2].append((v1,wt))
                    i+=1
        else:
            print('invalid data!')

    return graph,edge_list

def Bellman_Ford(ver,edge_list):
    sourceNode=int(input(f'Enter the source node between 0 and {ver-1} inclusive:- ') )
    if sourceNode<0 or sourceNode>=ver:
        return 'invalid source node!'
    wt_list=[INFINITE for i in range(ver)]
    wt_list[sourceNode]=0

    for i in range(ver-1):
        for u,v,weight in edge_list:
            if wt_list[u] != INFINITE and wt_list[v]>wt_list[u]+weight:
                wt_list[v]=wt_list[u]+weight
        
              
    for u,v,weight in edge_list:
        if  wt_list[u] != INFINITE and wt_list[v]>wt_list[u]+weight:
            return 'negative cycle exits!'
    
    return wt_list


ver,edges=[int(x) for x in input('Enter the no. of vertices and edges(separated by space) respectively:- ').split(' ')]
graph,edge_list=wtd_graph(ver,edges,directed=True)
print(Bellman_Ford(ver,edge_list))

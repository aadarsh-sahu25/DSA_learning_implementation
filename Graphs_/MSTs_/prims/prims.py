import heapq
INITIAL_WT=77777

def wtd_graph(vertices,edges,directed=False):
    graph=[[] for i in range(vertices)]
    
    i=0
    while i<edges:
        v1,v2,wt=[int(x) for x in input('Enter the vetices and weight(separated by space) respectively: ').split(' ')]
        if v1>=0 and v1<vertices and v2>=0 and v2<vertices:
                if any(ver==v2 for ver,wt in graph[v1]):
                    print('edge already exist!')
                else:
                    graph[v1].append((v2,wt))
                    if not directed:
                        graph[v2].append((v1,wt))
                    i+=1
        else:
            print('invalid data!')

    return graph


def MST(vertices,graph,sourceNode):
    mst_list=[0 for i in range(vertices)]
    weight=[INITIAL_WT for i in range(vertices)]
    parent=[-1 for i in range(vertices)]
    weight[sourceNode],parent[sourceNode]=0,0
    min_heap=[(0,sourceNode)]
    while min_heap:
        wt,node=heapq.heappop(min_heap)
        if mst_list[node]:
            continue
        mst_list[node]=1
        for neighbours in graph[node]:
            if not mst_list[neighbours[0]]:
                if neighbours[1]<weight[neighbours[0]]:
                    parent[neighbours[0]]=node
                    weight[neighbours[0]]=neighbours[1]
                    heapq.heappush(min_heap, (neighbours[1], neighbours[0]))

    return weight,parent

ver,edges=[int(x) for x in input('Enter the pair of  vertices and edges present in the graph respectively:- ').split(' ')]
graph=wtd_graph(ver,edges)
cost_list,parent_list=MST(ver,graph,int(input('Enter the source node:- ')))
print('minimum spanning tree:- ')
for i in range(ver):
    print(i ,'  parent: ',parent_list[i],'  cost: ',cost_list[i])

print('total mst cost:- ',sum(cost_list))

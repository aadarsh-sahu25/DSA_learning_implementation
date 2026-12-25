import heapq
INITIAL_WT=float('inf')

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


def dijkstra(graph,ver,sourceNode):
    visited_list=[0 for i in range(ver)]
    wt_list=[INITIAL_WT for i in range(ver)]
    parent_list=[-1 for i in range(ver)]
    wt_list[sourceNode]=0
    min_heap=[(0,sourceNode)]
    
    while min_heap:
        wt,node=heapq.heappop(min_heap)
        if visited_list[node]==1:
            continue
        visited_list[node]=1
        for neighbours in graph[node]:
            if not visited_list[neighbours[0]]:
                newWt=neighbours[1] + wt_list[node]
                if newWt < wt_list[neighbours[0]]:
                    wt_list[neighbours[0]]= newWt
                    parent_list[neighbours[0]]=node
                    heapq.heappush(min_heap,( wt_list[neighbours[0]],neighbours[0]))

    return wt_list,parent_list


ver,edges=[int(x) for x in input('Enter the pair of  vertices and edges present in the graph respectively:- ').split(' ')]
graph=wtd_graph(ver,edges)
cost_list,parent_list=dijkstra(graph,ver,int(input('Enter the source node:- ')))
print('shortest path from source node:-  ')
for i in range(ver):
    print(i ,'  parent: ',parent_list[i],'  cost: ',cost_list[i])

print('total mst cost:- ',sum(cost_list))

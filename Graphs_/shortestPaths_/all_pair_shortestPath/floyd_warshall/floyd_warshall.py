INFINITE=float('inf')

def wtd_graph(ver,edges,directed=False):
    graph=[[INFINITE]*ver for  i in range(ver)]
    for i in range(ver):
        graph[i][i]=0
    j=0
    while j<edges:
        v1,v2,wt=[int(x) for x in input('Enter the pair of connected vertices and cost respectively:-').split(' ')]
        if 0<=v1<ver and 0<=v2<ver:
            graph[v1][v2]=wt
            if not directed:
                graph[v2][v1]=wt
            j+=1
        else:
            print('invalid data,try again')

    return graph

def all_pair_shortestPath(graph,ver):
    
    for k in range(ver):
        soln_matrix=[[0]*ver for i in range(ver)]
        for i in range(ver):
            for j in range(ver):
                soln_matrix[i][j]=min( graph[i][j] , graph[i][k]+graph[k][j] )

        graph=soln_matrix

    return soln_matrix

def main():
    ver,edges=map(int,input('Enter the no. of vertices and edges respectvely:- ').split())
    graph=wtd_graph(ver,edges,directed=True)
    dummy=graph.copy()
    shortest_path=all_pair_shortestPath(dummy,ver)
    for i in range(ver):
        for j in range(ver):
            print(shortest_path[i][j],end=' ')
        print()

if __name__=='__main__':
    main()

def matrix_represn(vertices,edges,directed=False):
    matrix=[[0]*vertices for i in range(vertices)]
    i=0
    while i<edges:
        v1,v2=[int(x) for x in input('Enter pair of vertices(separated by space) connected:- ').split(' ')]
        if v1>=0 and v1<vertices and v2>=0 and v2<vertices:
            if matrix[v1][v2]==1:
                print('edge already exist!')
                
            else:
                matrix[v1][v2]=1
                if not directed:
                    matrix[v2][v1]=1
                i+=1
        else:
            print('invalid data!')

    return matrix

def display_graph(matrix):
    for i in matrix:
        for j in i:
           print(j,end=' ')
        print()


ver=int(input('Enter the no. of vertices: '))
edges=int(input('Enter the no. of edges: '))
matrix=matrix_represn(ver,edges)
print('matrix representation of graph:')
display_graph(matrix)

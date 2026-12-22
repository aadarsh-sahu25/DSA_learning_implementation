
import sys
sys.path.append(r'C:\Users\aadar\Desktop\aadarsh_work\dsa_Github\graph_\graph_representation')
from listRepresentation import list_represn

def DFS(vertices, edges):
    graph = list_represn(vertices)
    graph.graph_formn(edges, True)

    color = ['w' for i in range(vertices)]
    topological_order = []
    possible = [1]

    for i in range(vertices):
        if color[i] == 'w':
            dfs_visit(color, i, graph, topological_order, possible)

        if possible[0] == 0:
            print('Topological order not possible!')
            return

    print('Topological order:', topological_order.reverse())


def dfs_visit(color, i, graph, topl_order, possible):
    color[i] = 'g'

    for j in graph.list[i]:
        if color[j] == 'w':
            dfs_visit(color, j, graph, topl_order, possible)

        elif color[j] == 'g':
            print('Back edge:', i, '->', j)
            possible[0] = 0
            return

        if possible[0] == 0:
            return
    # topl_order.insert(0,i)    # increase time complexity as req. shifting elements to right
    topl_order.append(i)
    color[i] = 'b'


ver, edges = map(int, input('Enter the no. of vertices and edges respectively: ').split())
DFS(ver, edges)

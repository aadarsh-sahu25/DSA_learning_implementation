   
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        color=['w' for i in range(len(isConnected))]
        provinces=0
        n=len(isConnected)
        for i in range(1,n+1):
            if color[i-1]=='w':
                provinces+=1
                self.dfs_visit(isConnected,i-1,color)
        return provinces
    
    def dfs_visit(self,isConnected,i,color):
        color[i]='g'
        for j in range(len(isConnected)):
            if color[j]=='w' and isConnected[i][j]==1:
                self.dfs_visit(isConnected,j,color)
        
        color[i]='b'

                
# finding no. of disconnected graphs(provinces) 

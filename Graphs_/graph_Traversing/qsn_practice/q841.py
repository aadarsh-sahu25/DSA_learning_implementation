class queue:
    def __init__(self):
        self.lis=[]
    def enque(self,data):
        self.lis.append(data)
    def deque(self):
        if self.lis:
            return self.lis.pop(0)
        
class Solution:

    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        visited=[0 for i in range(len(rooms))]
        visited[0]=1
        que=queue()
        que.enque(0)
        while que.lis:
            node=que.deque()
            for element in rooms[node]:
                if not visited[element]:
                    que.enque(element)
                    visited[element]=1
        if sum(visited)!=len(rooms):
            return False
        else:
            return True        

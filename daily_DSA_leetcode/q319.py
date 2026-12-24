class Solution:
    def bulbSwitch(self, n: int) -> int:
        '''
        bulbs=[1 for i in range(n)]
        for i in range(2,n+1):
            for j in range(i-1,n,i):
                if bulbs[j]==1:
                    bulbs[j]=0
                else:
                    
                    bulbs[j]=1
        return sum(bulbs)
        '''
        return int(n**0.5)

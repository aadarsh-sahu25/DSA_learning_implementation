# ist thinking, brute force approach time complexity O(n^2)
'''
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        lis=[]
        data=1
        i,j=0,1
        while i<len(temperatures)-1:
            if j==len(temperatures):
                lis.append(0)
                i+=1
                j=i+1
                data=1
                continue
            if temperatures[j]>temperatures[i]:
                lis.append(data)
                i+=1
                j=i+1
                data=1
            else:
                j+=1
                data+=1
        lis.append(0)
        return lis
'''
#stack approach
class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        answer=[0]*len(temp)
        lis=[]
        for i in range(len(temp)):
            while lis and temp[i]>temp[lis[-1]]:
                m=lis.pop()
                answer[m]=i-m

            lis.append(i)
        return answer

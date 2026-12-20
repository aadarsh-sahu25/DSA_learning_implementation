class Solution:
    
    def subArrayRanges(self, nums: list[int]) -> int:
        sum=0
        for i in range(len(nums)-1):
            maxi,mini=nums[i],nums[i]
            for j in range(i+1,len(nums)):
                if nums[j]>maxi:
                    maxi=nums[j]
                if nums[j]<mini:
                    mini=nums[j]
                
                sum+=maxi-mini
        return sum

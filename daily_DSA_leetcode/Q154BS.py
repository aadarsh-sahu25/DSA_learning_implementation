class Solution:
    def findMin(self, nums: list[int]) -> int:
        beg=0
        end=len(nums)-1
        mini=0
        while beg<=end:
            mid=beg+(end-beg)//2
            if nums[mid]<nums[mini]:
                mini=mid
            if nums[end]>nums[mid]:  # left part me ya mid min hoga
                end=mid-1    
            
            elif nums[mid]>nums[end]:  # right part or mid
                beg=mid+1
            else:
                end-=1  # kahi v ho sakta hai
        return nums[mini]

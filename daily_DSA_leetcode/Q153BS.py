class Solution:
    def findMin(self, nums: list[int]) -> int:
        beg,end=0,len(nums)-1
        mid=0
        mini=0
        while beg<=end:
            mid=beg+(end-beg)//2
            if nums[mid]<nums[mini]:
                mini=mid

            if nums[end]>nums[mid]:
                end=mid-1
            else:
                beg=mid+1
        return nums[mini]
            

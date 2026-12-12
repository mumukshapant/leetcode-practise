class Solution:
    def maxArea(self, nums: list[int]) -> int:
        
        i,j= 0, len(nums)-1
        maxarea=0 
        
        while i<=j: 
            area = min(nums[i],nums[j]) *(j-i)
            maxarea =max(area, maxarea)

            if nums[i]>nums[j]: 
                j-=1 
            else : 
                i+=1 
        return maxarea
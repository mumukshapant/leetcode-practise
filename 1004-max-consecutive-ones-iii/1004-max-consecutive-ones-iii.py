class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l=0 
        curr =0
        res=0 

        for r in range(len(nums)):
            if nums[r]==0 : 
                curr+=1 
            
            while curr>k: 
                if nums[l]==0 : 
                    curr-=1
                l+=1
        
            res=max(res, r-l+1)
        return res 
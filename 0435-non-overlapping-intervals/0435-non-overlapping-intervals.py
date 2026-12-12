class Solution(object):
    def eraseOverlapIntervals(self, nums):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        
        nums.sort(key=lambda x:x[1])
        # print(nums )

        prev=nums[0]
        res=[]

        for i in range(1,len(nums)):
            curr= nums[i]

            if prev[1]> curr[0]: 
                res.append(curr)
            else: 
                prev= curr 
        return len(res)

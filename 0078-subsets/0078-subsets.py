class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        # recursion with memoization - because we dont need duplicates 
        curr, res= [],[]

        def helper(index): 
            if index==len(nums) : 
                res.append(curr[:])
                return res 
            
            curr.append(nums[index]) #include
            helper(index+1)

            curr.remove(nums[index]) #exclude
            helper(index+1)
        
        helper(0)
        return res 




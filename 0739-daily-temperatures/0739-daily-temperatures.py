class Solution(object):
    def dailyTemperatures(self, nums):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        
        st=[]
        res=[0]*len(nums)

        for i in range(len(nums)):
            while st and nums[st[-1]] < nums[i]: 
                j= st.pop() 
                res[j] = i-j
            st.append(i)
        
        return res 
        
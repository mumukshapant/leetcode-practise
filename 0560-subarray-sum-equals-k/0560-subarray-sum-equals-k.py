class Solution(object):
    def subarraySum(self, nums, k):
        
        map={0:1}
        
        count=0
        runningsum=0 

        for i in nums: 
            runningsum +=i  

            rem=runningsum-k

            if rem in map: 
                count+=map[rem]

            map[runningsum]= map.get(runningsum, 0) + 1
        return count 

        
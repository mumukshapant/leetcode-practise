class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        freq=Counter(nums)
        # buckets= [[]]
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, frequency in freq.items(): 
            buckets[frequency].append(num)
        
        res=[]
        for b in buckets[::-1]: 
            for num in b: 
                res.append(num)
                k-=1
            
            if k==0: 
                return res



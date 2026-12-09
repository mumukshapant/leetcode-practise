class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
       
        
        arr=[ [] for _ in range(len(nums)+1) ]
        print(arr)
        
        
        '''
        1--3
        2--2 
        3--1 
        '''
        for ch,freq in Counter(nums).items(): 
            arr[freq].append(ch)
        res=[]

        for i in range(len(arr)-1,-1,-1): 
            if arr[i]: 
                res.extend(arr[i]) # adds individual elements to the result.
            if len(res)>=k: 
                return res
          


        

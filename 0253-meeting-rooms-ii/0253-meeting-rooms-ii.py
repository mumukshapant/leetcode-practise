class Solution:
    def minMeetingRooms(self, nums: list[list[int]]) -> int:
        nums.sort(key= lambda x : x[0])
        # 0,30 ; 5,10; 15,20 

        if len(nums)==1 : 
            return 1
        
        pq=[] 
        heapq.heappush(pq,nums[0][1])
        prev= nums[0] # 0,30 
        count=1

        for i in range(1,len(nums)): 
            curr=nums[i] #5,10 
            if pq[0] <= curr[0]: 
                heapq.heappop(pq)
               
            heapq.heappush(pq,curr[1])

        return len(pq)


            

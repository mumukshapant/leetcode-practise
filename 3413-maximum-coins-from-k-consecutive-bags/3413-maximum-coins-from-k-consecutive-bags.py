class Solution(object):
    def maximumCoins(self, coins, k):
        """
        :type coins: List[List[int]]
        :type k: int
        :rtype: int
        """
        coins.sort()
        n=len(coins)
        ans=-1

        starts_arr= [l for l,r,c in coins]

        prefix=[0]

        for l,r,c in coins: 
            total = (r-l+1)*c
            prefix.append(prefix[-1]+total)
        
        def getPrefix(x): 
            idx = bisect_right(starts_arr, x) - 1
            
            if idx < 0:
                return 0
            
            l,r,c=coins[idx]
            prev = prefix[idx]
            curr = (min(x, r) - l + 1) * c

            return prev+curr


        for l,r,c in coins: 

            #case 1: 
            start, end = l, l+k-1
            total = getPrefix(end)-getPrefix(start-1) # coins in [start, end]
            ans = max(ans, total)

            #case 2: 
            start, end = r-k+1,r
            total = getPrefix(end)-getPrefix(start-1) # coins in [start, end]
            ans = max(ans, total)

        return ans
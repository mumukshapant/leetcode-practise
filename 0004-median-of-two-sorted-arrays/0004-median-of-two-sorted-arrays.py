class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        n1,n2 = len(nums1),len(nums2)
        if n2<n1: 
            return self.findMedianSortedArrays(nums2, nums1)
        
        n=n1+n2
        half = (n+1)//2
        lo,hi = 0,n1
        median = 0

        while lo<=hi: 
            mid1= lo+(hi-lo)//2
            mid2= half-mid1

            l1= nums1[mid1-1] if mid1>0 else float('-inf')
            r1=nums1[mid1] if mid1<n1 else  float('inf')
            
            l2=nums2[mid2-1]if mid2>0 else float('-inf')
            r2= nums2[mid2] if mid2<n2 else  float('inf')

            #valid partition : l1<=r2 and l2<=r1
            if l1 <= r2 and l2 <= r1: 
                if n%2==0: 
                    return (max(l1,l2)+min(r1,r2)) / 2.0
                else: 
                    return max(l1,l2)
            elif l1>r2: 
                hi= mid1-1
            else: 
                lo= mid1+1
        return -1
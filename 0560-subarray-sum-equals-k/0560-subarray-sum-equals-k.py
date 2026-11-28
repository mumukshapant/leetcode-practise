class Solution(object):
    def subarraySum(self, nums, k):
        l = 0
        currsum = 0
        count = 0

        for r in range(len(nums)):
            currsum += nums[r]

            while currsum > k and l <= r:
                currsum -= nums[l]
                l += 1

            if currsum == k:
                count += 1

        return count
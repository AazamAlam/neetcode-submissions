class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curSum = 0
        maximum = nums[0]

        for n in nums:
            if curSum < 0: #discard negative prefix
                curSum = 0
            curSum += n
            maximum = max(maximum, curSum)
        
        return maximum
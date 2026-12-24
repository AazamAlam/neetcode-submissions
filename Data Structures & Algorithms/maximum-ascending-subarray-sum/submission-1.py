class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        total = nums[0]
        maximum = nums[0]
        for i in range(1, len(nums)):
            if nums[i] <= nums[i - 1]:
                total = 0 #restart sequence
            total += nums[i]
            maximum = max(maximum, total)
        
        return maximum
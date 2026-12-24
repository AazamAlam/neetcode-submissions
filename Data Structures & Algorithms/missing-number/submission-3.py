class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums += list(range(0, len(nums) + 1))
        print(nums)
        res = 0
        for num in nums:
            res ^= num
        return res
class Solution:
    def jump(self, nums: List[int]) -> int:
        count = limit = next_limit = 0 #number of steps
        for i in range(0, len(nums) - 1):
            next_limit = max(nums[i] + i, next_limit)
            if i == limit:
                limit = next_limit
                count += 1
        return count
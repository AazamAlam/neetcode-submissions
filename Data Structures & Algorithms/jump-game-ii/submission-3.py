class Solution:
    def jump(self, nums: List[int]) -> int:
        count = 0 #number of steps
        limit = 0
        next_limit = 0
        for i in range(0, len(nums) - 1):
            next_limit = max(nums[i] + i, next_limit)
            if i == limit:
                limit = next_limit
                count += 1
            print(next_limit)
        return count